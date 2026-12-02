/* Levion Resources: "Three ways to work" pinned scroll sequence (GSAP + ScrollTrigger)
   Desktop with motion allowed: the section pins and the three engagement models
   play out on the resource grid. Mobile / reduced motion: static stacked layout. */
(() => {
  const section = document.querySelector("[data-models]");
  if (!section || !window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);

  const header = document.querySelector("[data-header]");
  const headerH = () => (header ? header.offsetHeight : 0);
  const mm = gsap.matchMedia();

  mm.add("(min-width: 1024px) and (prefers-reduced-motion: no-preference)", () => {
    section.classList.add("is-enhanced");

    const q = gsap.utils.selector(section);
    const panels = q(".model-panel");
    const dedicated = q(".aug__dedicated")[0];
    const dept = q(".aug__dept")[0];
    const project = q(".aug__project")[0];
    const fill = q(".aug__project-fill")[0];
    const team = q(".aug__team");
    const steps = q(".mp li");
    const bars = q(".mp__bar span");

    gsap.set(panels, { autoAlpha: 0, y: 28 });
    gsap.set(panels[0], { autoAlpha: 1, y: 0 });
    gsap.set(dedicated, { scale: 0, transformOrigin: "0% 100%" });
    gsap.set(dept, { scaleY: 0, transformOrigin: "50% 100%" });
    gsap.set(project, { autoAlpha: 0 });
    gsap.set(fill, { scaleX: 0 });
    gsap.set(bars, { scaleX: 0 });

    const solid = getComputedStyle(dedicated).backgroundColor;
    const hollow = solid.replace("rgb(", "rgba(").replace(")", ", 0)");

    const setActive = (p) => {
      const idx = Math.min(2, Math.floor(p * 3));
      steps.forEach((s, i) => s.classList.toggle("is-active", i === idx));
    };
    setActive(0);

    const tl = gsap.timeline({
      defaults: { ease: "none" },
      scrollTrigger: {
        trigger: section,
        start: () => "top " + headerH() + "px",
        end: "+=270%",
        pin: true,
        scrub: 0.6,
        anticipatePin: 1,
        invalidateOnRefresh: true,
        onUpdate: (self) => setActive(self.progress)
      }
    });

    // 1. Dedicated professional: the quarter disc completes the team, like the logo
    tl.from(team, { opacity: 0.4, duration: 0.3, stagger: 0.02 }, 0)
      .to(dedicated, { scale: 1, duration: 0.55, ease: "back.out(1.7)" }, 0.15)
      .to(bars[0], { scaleX: 1, duration: 1 }, 0)

    // 2. Outsourced department: a whole block of capacity alongside the team
      .to(panels[0], { autoAlpha: 0, y: -28, duration: 0.22 }, 1)
      .to(panels[1], { autoAlpha: 1, y: 0, duration: 0.22 }, 1.12)
      .to(dedicated, { backgroundColor: hollow, duration: 0.2 }, 1)
      .to(dept, { scaleY: 1, duration: 0.6, ease: "power3.out" }, 1.12)
      .to(bars[1], { scaleX: 1, duration: 1 }, 1)

    // 3. Project: a defined deliverable that fills to completion
      .to(panels[1], { autoAlpha: 0, y: -28, duration: 0.22 }, 2)
      .to(panels[2], { autoAlpha: 1, y: 0, duration: 0.22 }, 2.12)
      .to(dept, { backgroundColor: hollow, duration: 0.2 }, 2)
      .to(project, { autoAlpha: 1, duration: 0.15 }, 2.05)
      .to(fill, { scaleX: 1, duration: 0.6 }, 2.15)
      .to(bars[2], { scaleX: 1, duration: 0.9 }, 2)
      .to([dedicated, dept], { backgroundColor: solid, duration: 0.15 }, 2.8)
      .to({}, { duration: 0.05 }, 2.95);

    return () => {
      section.classList.remove("is-enhanced");
      gsap.set([panels, dedicated, dept, project, fill, bars, team], { clearProps: "all" });
    };
  });
})();
