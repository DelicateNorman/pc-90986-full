# PC-90986 work log

## Prior contributions and scope

We checked [Haraux](https://arxiv.org/abs/2612.22629), Theorem 1 and Remarks 3, 6 and 8, and the [problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/). The statement asks for sufficiency with both initial waves bounded. Haraux supplies necessity. The public issue search included the two number formats and the dry-friction string description. These searches do not certify priority.

[Proposal 8862](https://github.com/OpenRSI-Foundation/physics-commons/issues/8862) contains the two-ray comparison and treats finitely many Lipschitz pieces. [Soga 9615](https://github.com/OpenRSI-Foundation/physics-commons/issues/9615) used one-sided bounds on finitely many arcs. [Our note 9706](https://github.com/OpenRSI-Foundation/physics-commons/issues/9706) obtained convergence and stopping under a missing-difference hypothesis. [Our note 9720](https://github.com/OpenRSI-Foundation/physics-commons/issues/9720) removed all but a single regular arc. The new argument in this submission handles the unrestricted bounded case, including data with oscillations in every interval. It does not require the convergence or structural theorems in those notes.

## Development and checks of the argument

* Compared the reflected characteristic formulation with the full graph at zero velocity. The two-ray comparison controls excess over the separation for each pair, even for discontinuous waves. We previously used it to propagate regular intervals. The new proof takes upper and lower extrema of the comparison over all nearby labels.
* Verified distinct roles for the two variables. First-coordinate Lipschitz continuity of the envelopes follows from the distance penalty. The second-coordinate speed at a strict separation is inherited from the transport equation. This step uses near maximizers at the later endpoint and controls bad times by a Lebesgue-point estimate independent of the selected ray.
* Used the reflected period relation to compare each envelope with its transpose from their last point of equality on a reflection line. Symmetry turns a speed assertion into a spatial slope assertion. The two excesses at each good label are nonincreasing, which keeps the classification of labels fixed during averaging.
* An initial complete draft invoked the uniform convergence theorem from 9706. The final proof replaces it by the convex truncation bound and a direct energy calculation. In both arguments the two envelope averages approach constants. The direct calculation identifies both constants as zero.
* Independent readings checked the transport representative after transposition, window overlap, the order of the supremum and the exceptional-set estimate, propagation from one point of contact to a quadrant, measurability of the contact classes, the one-period integral of velocity, the primitive along characteristics, and testing the bounded weak-star limit against indicators. A finite grid with a common derivative bound would not suffice to prove the result for arbitrary data.

## Exact controls on an explicit motion

Use the parabolic family of Haraux, Remark 6, and the formula in Section 15 of [the proposal note](https://github.com/DelicateNorman/friction-reflections/blob/a02641b5dc3eea349787aba0b5b673e214b6d3bc/proof.md). Set length one, shift the last stop to time zero and choose the overall sign so the terminal displacement is $x(1-x)/2$. Extend the earlier blocks to every negative integer start. On $i\le t\le i+1$, $i<0$, put $j=-i$, $\tau=t-i$, and
$$
 u=(-1)^i\big[(j+1/2)x(1-x)-j\tau^2+
                j(\tau-x)_+^2+j(\tau-1+x)_+^2\big].
$$
For $t\ge0$ use the terminal displacement. On an open moving block the velocity has sign $-(-1)^i$ in the interior and the wave operator gives $(-1)^i$. The squared positive parts are characteristic and contribute no source. The polynomial at $\tau=1$ reduces to $(-1)^i(1/2-j)x(1-x)$, exactly the next block's value at zero age, and the velocity is zero at both joins. The displacement vanishes at both ends and the odd periodic extension matches slopes there. Thus no extra measure occurs at a time join or a reflected boundary. Every restriction starting at a finite negative integer has bounded initial waves.

For this extended example put $g(z)=1-{\rm dist}(z,4\mathbb Z)$. At $s+p\ge0$ one has $A(s,p)=g(s-p)$. At $s+p<0$ the speed bound from the stop gives $|A(s,p)|\le1-s-p$. For any integer label $y$ and $y+p\le0$, one has
$$
                 A(y,p)=(-1)^y(1-y-p).
$$
Indeed on the moving blocks the reflected friction on $x=y-t$ has sign $(-1)^y$, since $\operatorname{sign}\sin(\pi(y-t))=(-1)^{y+1+i}$ for $i<t<i+1$. The endpoint value at $p=-y$ is $(-1)^y$.

For $\epsilon=\pm1$ the upper envelope of $\epsilon A$ is
$$
       \max\{\epsilon g(s-p),\ 1-s-p\}.
$$
A moving candidate is bounded by the second entry after subtracting the distance, and a stationary one by the first. For $s+p<0$ the second dominates, and a preceding integer of the right parity attains it. For $s+p\ge0$ the first is attained at $s$. If the second exceeds it then $0\le s+p<2$, and an integer of the needed parity at or immediately before $-p$ lies within distance four of $s$ and attains the second entry. Thus the interval of radius four suffices in this example even with the continuation to negative times. This separate calculation avoids applying the uniform-in-time bound of the main proof to the entire backward extension.

The test computes the wave from the reflected polynomials, then maximizes on a rational mesh containing the indicated attaining labels. It compares with the closed form, transposes the labels, checks the periods, follows the gaps and tests strict pursuit where both consecutive endpoints have a strict gap from the transpose. In the moving blocks a strict velocity fixes the sign of friction. On the meshes, the possible changes of the polynomial expressions for fixed second label occur at grid points (integer first labels, integral times or reflected boundaries). The three runs have 29,750 signed tests including moving and stationary states. Changing the distance coefficient to zero or two breaks symmetry of the tested window extrema. Symmetry of the original wave also fails, as it must while moving.
