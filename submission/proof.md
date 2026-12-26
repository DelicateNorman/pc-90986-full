---
title: "Finite stopping of a string with dry friction for all bounded initial waves"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-90986"
---

# Statement

**Theorem.** Let $L>0$ and take arbitrary real initial data
$$
       u_0\in H^1_0(0,L),\qquad u_0',u_1\in L^\infty(0,L).
$$
For the fixed-end energy solution of
$$
       u_{tt}-u_{xx}=-f,\qquad f\in{\rm Sgn}(u_t),
       \qquad {\rm Sgn}(0)=[-1,1],
$$
there is a finite $T$ such that $u_t(t,\cdot)=0$ in $L^2(0,L)$ for **every** $t\ge T$.

This answers [PC-90986](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/) affirmatively. Together with the necessity theorem of Haraux [1], it gives the exact class of energy data that stop. No bound on the variation, number of moving fronts or derivative of the initial waves is imposed.

We recall the characteristic comparison used for partial results in [2]. The proof here is self-contained for the energy solution in the question. The new idea is to enclose the possibly very irregular wave between two functions that are separately 1-Lipschitz. Each becomes symmetric under interchange of the characteristic coordinates after one passage between reflections. If the envelopes never touch, every label forces a persistent unit slope of one of them. Time averaging contradicts this.

# Characteristic coordinates

Let $P=2L$, $v=u_t$ and extend $u,v,f$ oddly with period $P$. Thus $u_x$ is extended evenly. The equation holds on the line by testing with the odd part of a periodic test. In coordinates $s=t+x,\ p=t-x$ write
$$
       A(s,p)=2(u_x+v)(t,x),\qquad A(p,s)=2(u_x-v)(t,x).
$$
Integration of the transport equation on rays gives
$$
 \begin{aligned}
  A(s,-s)&=2(u'_0+u_1)(s),\\
  A(s+P,p-P)&=A(s,p),\\
  A_p(s,p)&\in-{\rm Sgn}(A(s,p)-A(p,s)).
 \end{aligned}                                                     \tag{1}
$$
Use a periodic full-measure set $\mathcal S$ of good first labels $s$ with the 1-Lipschitz representatives $A(s,\cdot)$ on $[-s,\infty)$. We require the inclusion almost everywhere along each such ray, the initial value on each, and the period relation everywhere on each. For precision, integrate the translated source from the initial line using Borel versions of the data and source, giving a jointly Borel representative, continuous in the second coordinate on every good ray. After this choice the graph inclusion with the same representative at the transposed point holds almost everywhere in the plane, since transposition preserves null sets. Fubini gives it almost everywhere along each ray after discarding a further null set of first labels. Periodicity extends by continuity along rays after countably many translations. Take the remaining good set Borel by discarding an additional periodic null set if necessary. The fields are locally bounded by transport and the initial bounds.

For $a,y\in\mathcal S$ put $d=|y-a|$. Then
$$
       (A(y,p)-A(a,p)-d)_+,\qquad (A(a,p)-A(y,p)-d)_+              \tag{2}
$$
are nonincreasing on the common ray domain. Indeed $|A(p,y)-A(p,a)|\le d$ for almost every $p$. Where either excess is positive, the two arguments of the sign graph are strictly ordered, giving the assertion by the chain rule.

We record two bounds. The energy identity for $E(t)=\tfrac12\int_0^L (u_x^2+v^2)\,dx$ is
$$
            E(t)+\int_0^t\int_0^L |v|\,dx\,dr=E(0),
$$
by $fv=|v|$ and the linear wave identity with the given source $-f$, for instance via Dirichlet sine projections. Thus the displacement is uniformly bounded and the velocity integrable in spacetime over a spatial period.

Also $|A|\le M=2\|u'_0+u_1\|_{L^\infty(0,P)}$ on every good ray. Indeed put $W=u_x+v$ on the extension. For any $C^1$ convex function $\Phi$, transport on rays and periodicity give
$$
 \frac{d}{dt}\int_0^P\Phi(W(t,x))\,dx
      =-\int_0^L f(t,x)\big(\Phi'(u_x+v)-\Phi'(u_x-v)\big)\,dx\le0 .
$$
One can integrate first over ray labels, since the source and the fields are bounded on each finite time interval. Apply this to $\Phi(z)=(|z|-M/2)_+^2$. The almost-everywhere bound extends by continuity on rays after removing a further periodic null set of labels.

For almost every $s\in[0,P]$ and every $p_0>0$ we have
$$
 \begin{aligned}
   &\int_{p_0}^\infty |A(s,p)-A(p,s)|\,dp<\infty,\\
   &\sup_{q\ge p_0}\left|\int_{p_0}^q A(p,s)\,dp\right|<\infty .
 \end{aligned}                                                    \tag{3}
$$
Indeed for the first assertion integrate also in $s$ and change coordinates back to $t,x$. The difference has magnitude $4|v|$ and at each time the range $0\le t+x\le P$ covers only one spatial period. The second assertion follows from
$$
              \partial_p u((s+p)/2,(s-p)/2)=-A(p,s)/4
$$
and the bounded displacement. The primitive identity holds on almost every such line by slicing the locally Lipschitz solution.

# Two envelopes

Fix $R>2M+2$. On $s+p>R$, for **all** real labels $s,p$ in this region define
$$
 \begin{aligned}
   U(s,p)&=\sup_{y\in\mathcal S,\ |y-s|\le R}
                                  \big(A(y,p)-|y-s|\big),\\
   V(s,p)&=\inf_{y\in\mathcal S,\ |y-s|\le R}
                                  \big(A(y,p)+|y-s|\big).
 \end{aligned}                                                     \tag{4}
$$
Both are separately 1-Lipschitz. This is immediate in $p$. In $s$, good labels arbitrarily close to $s$ give $U\ge-M$ and $V\le M$, so no label at distance greater than $2M$ is needed. Thus for $s$ and a nearby label both extrema can be taken over the common part of the windows. Subdivision gives the asserted Lipschitz property. In particular both envelopes are continuous. For good $s$,
$$
                       V(s,p)\le A(s,p)\le U(s,p),
$$
and $V\le U$ everywhere by density. Taking the supremum in (2) over the fixed window at each good $s$ shows that both
$$
                  U(s,p)-A(s,p),\qquad A(s,p)-V(s,p)              \tag{5}
$$
are nonincreasing in $p$. The unsigned gap $U-V$ is therefore nonincreasing in $p$ for all $s$ by continuity. Both envelopes have the period relation in (1).

**Envelope speeds.** For fixed $s$, at almost every $p$ we have
$$
 \begin{aligned}
        U(s,p)>A(p,s)&\quad\Longrightarrow\quad U_p(s,p)=-1,\\
        V(s,p)<A(p,s)&\quad\Longrightarrow\quad V_p(s,p)= 1 .
 \end{aligned}                                                     \tag{6}
$$
Here the target $h(p)=A(p,s)$ need only be measurable. We give the detail for $U$ since neither a maximizing label nor an interval of strict ordering need exist. Take a Lebesgue point $p$ of $h$ where $U(s,\cdot)$ is differentiable and $U(s,p)>h(p)+4\eta$ for some $\eta>0$. For $0<\delta<\eta/2$, choose a good $y$ in the window such that $B_y(q)=A(y,q)-|y-s|$ satisfies
$$
                 B_y(p+\delta)> U(s,p+\delta)-\delta^2 .
$$
For all sufficiently small $\delta$, $B_y(q)>h(p)+2\eta$ throughout $[p,p+\delta]$ by both Lipschitz bounds. Except on a set of length $o(\delta)$ we have $h(q)\le h(p)+\eta$, hence
$$
               A(y,q)>h(q)+|y-s|\ge A(q,y).
$$
Thus $B_y'=-1$ there almost everywhere by (1), and $B_y'\le1$ elsewhere. The exceptional length bound depends only on $h,p,\eta$. The additional transport null set may depend on the chosen $y$ without affecting the integral. Integration gives $U(s,p+\delta)\le U(s,p)-\delta+o(\delta)$. This proves the first assertion and negation gives the second.

# Reflection and symmetry

For $s+p>R+P$,
$$
                U(s,p)=U(p,s),\qquad V(s,p)=V(p,s).               \tag{7}
$$
In fact choose the last $q=s+jP\le p$, $j\in\mathbb Z$. We have $s+q>R$ and $U(s,q)=U(q,s)$ by periodicity. Along $[q,p]$ compare $U(s,\cdot)$ to the 1-Lipschitz target $U(\cdot,s)$. Wherever the former is higher, it is above $A(\cdot,s)$ on good labels and has derivative $-1$ almost everywhere by (6). Hence the positive part of the difference is nonincreasing, and $U(s,p)\le U(p,s)$. Interchange $s,p$ to get equality. Negation gives symmetry for $V$.

It follows that $U-V$ is nonincreasing in each coordinate on this late half-plane. A single point of equality therefore forces equality throughout its upper right quadrant. By squeezing $A$ and using (7), the velocity then vanishes almost everywhere for all sufficiently late times in the physical strip $0<x<L$. Continuity in $L^2$ gives stopping. Thus if there is no finite stop we must have
$$
                     U(s,p)>V(s,p)\quad(s+p>R+P).               \tag{8}
$$

# Persistent slopes are impossible

By (6), (7) and Fubini we obtain for almost every pair in this late half-plane
$$
 \begin{aligned}
      U(s,p)>A(s,p)&\quad\Longrightarrow\quad U_s(s,p)=-1,\\
      V(s,p)<A(s,p)&\quad\Longrightarrow\quad V_s(s,p)= 1 .
 \end{aligned}                                                     \tag{9}
$$
Fix $s\in[0,P]\cap\mathcal S$ and $p_0>R+P$ independent of $s$. Under (8) there are just two possibilities relevant to (9).

* If $A(s,p)$ never equals $U(s,p)$ for $p\ge p_0$, the first strict inequality in (9) persists.
* If equality with $U$ holds once, it persists thereafter by (5). Then $A(s,p)>V(s,p)$ for **every** $p\ge p_0$. Indeed any earlier equality with $V$ would likewise persist and contradict (8).

These classes are measurable, for example by checking upper contact at integer $p\ge p_0$ using persistence. Thus on one fixed class $U_s=-1$ for almost every pair with $p\ge p_0$, and on its complement among good labels $V_s=1$ for almost every such pair.

For almost every such $s$ both gaps in (5) tend to zero. Indeed if the first had a positive limit, then $U(s,p)>A(p,s)$ outside a set of $p$ of finite measure by (3). Equation (6) would force $U_p(s,p)=-1$ almost everywhere outside this set, impossible for a bounded 1-Lipschitz function on a half-line. Similarly for the second gap.

Average both envelopes over $p_0\le p\le p_0+T$. The average of $A(s,p)$ tends to zero for almost every $s\in[0,P]$ by both parts of (3). Hence so do the averages of $U$ and $V$, and boundedness gives convergence in $L^1(0,P)$. Their derivatives in $s$ are bounded in absolute value by one and converge weak-star in $L^\infty(0,P)$ to zero, first by testing against compactly supported smooth functions and then by density in $L^1$. But the derivative of the first average equals $-1$ almost everywhere on the first class for every $T$, and the derivative of the second equals $1$ almost everywhere on the second class. Testing against the indicators shows both classes have measure zero, impossible. This proves the theorem.

# References

1. A. Haraux, [A sharp lower bound for the stopping time of the string with dry friction](https://arxiv.org/abs/2612.22629), Theorem 1 and Remark 3.
2. X. Zhang and Z. Cui, [Finite stopping for a dry-friction string from a missing difference](https://github.com/DelicateNorman/pc-90986/blob/d55d548f075431d513900f7df70ad72d3ff9b941/submission/proof.md), [submission 9706](https://github.com/OpenRSI-Foundation/physics-commons/issues/9706), Section 2. The two-label comparison was also used in [proposal 8862](https://github.com/OpenRSI-Foundation/physics-commons/issues/8862).
