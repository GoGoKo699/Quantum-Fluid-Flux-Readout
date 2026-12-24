"""Finite checks of the cubic readout, using amplitudes and exhaustive sums."""

from itertools import product
from math import exp, prod, sin, sqrt

import numpy as np


def check(actual, predicted):
    np.testing.assert_allclose(actual, predicted, rtol=1e-11, atol=1e-12, equal_nan=False)


def state(signs, t, r):
    """Normalized amplitudes conditional on one group. Rows are addresses."""
    x, y, z = np.asarray(signs).T
    raw = np.column_stack((np.full(len(x), r), sqrt(1+t)*x, sqrt(1-t)*y, z))
    return raw / np.linalg.norm(raw)


def outcomes(a, b, scale):
    """(Probability, score) after a Hadamard on two specified basis states."""
    return [((a+b)**2/2, scale), ((a-b)**2/2, -scale), (1-a*a-b*b, 0.)]


def moments(events):
    check(sum(p for p, _ in events), 1)
    return np.array([sum(p*x**k for p, x in events) for k in (1, 2)])


def marks(psi, c):
    for i, row in enumerate(psi):
        # CNOT(high,low) permutes 10 and 11. Then H acts on high.
        permuted = row[[0, 1, 3, 2]].reshape(2, 2)
        ports = np.array([[1., 1.], [1., -1.]]) @ permuted / sqrt(2)
        yield ports[0, 1]**2, i, c/2
        yield ports[1, 1]**2, i, -c/2
        yield np.sum(ports[:, 0]**2), i, 0.


def second(psi, i, r):
    # Hadamard every address bit for label zero, XOR i for label three.
    length = len(psi)
    a = psi[:, 0].copy()
    for bit in range(length.bit_length()-1):
        pairs = a.reshape(-1, 2, 1 << bit)
        lo, hi = pairs[:, 0].copy(), pairs[:, 1].copy()
        pairs[:, 0], pairs[:, 1] = (lo+hi)/sqrt(2), (lo-hi)/sqrt(2)
    b = psi[np.arange(length) ^ i, 3]
    # Keep the two interferometer ports only at output address zero.
    return outcomes(a[0], b[0], (3+r*r)*sqrt(length)/(2*r))


def check_fixed_batches():
    # Isolate the covariance contribution by replacing each retained mark
    # with its known group mean. Enumerate every assignment of the first batch.
    for groups, m in product(range(1, 7), range(1, 6)):
        means = [(-1)**j*(j+1)/groups for j in range(groups)]
        q = 1-(1-1/groups)**m
        gamma = (1-2/groups)**m-(1-1/groups)**(2*m) if groups > 1 else 0.
        diagonal = sum(x*x for x in means)
        predicted = (q*(1-q)*diagonal + gamma*(sum(means)**2-diagonal))/(groups*q)**2
        moment = 0.
        for record in product(range(groups), repeat=m):
            estimate = sum(means[j] for j in set(record))/(groups*q)
            moment += (estimate-sum(means)/groups)**2
        check(moment/groups**m, predicted)
    print("PASS  30 fixed-batch occupancy distributions with mixed signs")


def check_gates():
    count = 0
    for length in (1, 2, 4, 8, 16):
        if length <= 2:
            tables = np.array(list(product((-1, 1), repeat=3*length))).reshape(-1, length, 3)
        else:
            tables = np.random.default_rng(length).choice((-1, 1), (3, length, 3))
        for signs, r, t in product(tables, (1., .25, 1/64), (.25, .375, .5)):
            c = 3+r*r
            psi = state(signs, t, r)
            first = list(marks(psi, c))
            for i, (x, y, z) in enumerate(signs):
                local = [(length*p, eta) for p, j, eta in first if i == j]
                check(moments(local), [sqrt(1-t*t)*x*y, c/2])
                check(moments(second(psi, i, r)), [z, c*(length+r**-2)/4])
                count += 1
    print(f"PASS  {count} marked addresses, both output moments")


def check_reuse():
    # Sum over the entire first record, including misses and zero scores.
    # The same record controls all k shots of the second batch.
    r, t, m, k = .375, .25, 1.75, 4
    groups = [np.array([[1, 1, -1], [1, -1, -1]]), np.array([[1, -1, 1]])]
    n, c = sum(map(len, groups)), 3+r*r
    mean = first_var = raw_second = 0.
    choices = []
    for signs in groups:
        size = len(signs)
        prob = size/n
        hit = 1-exp(-m*prob)
        psi = state(signs, t, r)
        options = [(1-hit, 0., 0.)]
        for p, i, eta in marks(psi, c):
            mu, sq = moments(second(psi, i, r))
            options.append((hit*p, prob*eta*mu/hit, prob*eta**2*sq/hit**2))
        choices.append(options)
        flux = sqrt(1-t*t)*np.prod(signs, axis=1).mean()
        mean += prob*flux
        first_var += prob**2*(c/(2*hit)-flux**2)
        raw_second += prob*(c/2)*c*(size+r**-2)/(4*hit)
    values = np.zeros(3)
    for record in product(*choices):
        prob, conditional, square = np.asarray(record).T
        u = sum(conditional)
        values += prod(prob)*np.array([1, u, u*u+(sum(square)-u*u)/k])
    check(values, [1, mean, (1-1/k)*(mean**2+first_var)+raw_second/k])
    print("PASS  two unequal groups, occupied and empty records, four reused shots")


def copies(triple, k, t, r):
    v = state([triple], t, r).ravel()
    result = np.ones(1)
    for _ in range(k):
        result = np.kron(result, v)
    return result


def trace_norm(a):
    return np.linalg.svd(a, compute_uv=False).sum()


def check_priors():
    # Each sign triple stays fixed across the k copies of one block.
    # Columns of A are weighted pure states. Root fidelity is ||A* B||_1.
    t, delta = .375, .25
    for r, k in product((1/8, .5, 1.), (1, 2, 3)):
        triples = list(product((-1, 1), repeat=3))
        v = np.array([copies(s, k, t, r) for s in triples]).T
        parity = np.prod(triples, axis=1)
        a, b = [v*np.sqrt((1+d*parity)/8) for d in (delta, -delta)]
        distance = trace_norm(a@a.T-b@b.T)/2
        if k == 1:
            check(distance, 0.)
            check(trace_norm(a.T@b), 1.)
        elif distance < 1e-5:
            raise AssertionError("Expected a detectable repeated-block signal")
        # Compare the two mixtures after disclosing the triple up to inversion.
        revealed = sum(trace_norm(a[:, [i, 7-i]].T@b[:, [i, 7-i]]) for i in range(4))
        overlap = ((3-r*r)/(3+r*r))**k
        check(revealed, sqrt(1-delta**2*(1-overlap**2)))
        if trace_norm(a.T@b) < revealed-1e-12:
            raise AssertionError("Discarding a tag decreased root fidelity")
    print("PASS  hidden triples and fidelity after revealing inversion pairs")


def check_characteristic():
    counts = (0, 1, 2)
    for r, h in product((.125, .5, 1.), (.01, .25, 1.)):
        matrix = np.zeros((4**sum(counts),)*2, dtype=complex)
        for signs in product((-1, 1), repeat=len(counts)):
            v = np.ones(1)
            for x, k in zip(signs, counts):
                v = np.kron(v, copies((x, x, x), k, .375, r))
            matrix += np.exp(1j*h*sum(signs))*np.outer(v, v)/2**len(counts)
        q = (3-r*r)/(3+r*r)
        check(trace_norm(matrix), prod(sqrt(1-q**(2*k)*sin(h)**2) for k in counts))
    print("PASS  characteristic operator for block counts (0, 1, 2)")


def check_token():
    # Build both branches of the filtered state in ordinary tensor products.
    signs = np.array([[1, -1, 1], [1, 1, -1]])
    for r, w, k in product((.125, .875, 1.), ([1., -1.], [2., 3.], [1., 1.]), range(4)):
        psi = state(signs, .375, r)
        c, length = 3+r*r, len(signs)
        strong = psi[:, 1:].ravel()
        check(strong@strong, 3/c)
        v = strong/np.linalg.norm(strong)
        token = psi*np.array([1., r/sqrt(3), r/sqrt(3), r/sqrt(3)])
        success = np.sum(token**2)
        check(success, 2*r*r/c)
        token /= sqrt(success)
        ref = sum(token[:, 0])/sqrt(length)
        u = np.zeros((length, 3))
        u[:, 2] = w/np.linalg.norm(w)
        u = u.ravel()
        low = np.array(1.)
        for _ in range(k):
            low = np.multiply.outer(low, v)
        high = np.multiply.outer(low, token[:, 1:].ravel())
        low *= ref
        source = np.r_[low.ravel(), high.ravel()]
        check(source@source, 1.)

        # The adjoint of contraction inserts u into every possible slot
        # and symmetrizes. Keep all slot indices, even for identical factors.
        up = np.multiply.outer(low, u)
        raised = sum(np.moveaxis(up, -1, i) for i in range(k+1))/(k+1)
        lowered = np.tensordot(high, u, axes=(-1, 0))
        image = np.r_[lowered.ravel(), raised.ravel()]
        mean = source@image
        var = image@image-mean**2
        p = u@v
        check(mean, p)
        check(var, (1-p*p)/(2*(k+1)))
        scale = sqrt(3*length)*np.linalg.norm(w)
        g = np.dot(w, signs[:, 2])
        check(scale*mean, g)
        # One filter trial. Return zero on failure and reweight on success.
        check(scale**2*(image@image)/success-g*g,
              scale**2*var/success+(1/success-1)*g*g)
    print("PASS  token filter, tensor contractions and rescaled variance")


if __name__ == "__main__":
    check_gates()
    check_reuse()
    check_fixed_batches()
    check_priors()
    check_characteristic()
    check_token()
