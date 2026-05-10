gsap.registerPlugin(ScrollTrigger);

// Initial Load Animation
const tl = gsap.timeline();

tl.from(".hero-title", {
    y: 50,
    opacity: 0,
    duration: 1,
    ease: "power3.out"
})
.from(".hero-subtitle", {
    y: 30,
    opacity: 0,
    duration: 1,
    ease: "power3.out"
}, "-=0.7")
.from(".fixed-garment-wrapper", {
    opacity: 0,
    scale: 0.8,
    duration: 1.5,
    ease: "power2.out"
}, "-=1");

// Move the garment horizontally based on scroll to make it dynamic
// It starts on the right, then moves to the left in the next section, then back to the center
gsap.to(".fixed-garment-wrapper", {
    scrollTrigger: {
        trigger: "#showcase-text",
        start: "top bottom",
        end: "bottom top",
        scrub: 1
    },
    left: "30%", // Move to the left when scrolling to showcase
    ease: "none"
});

gsap.to(".fixed-garment-wrapper", {
    scrollTrigger: {
        trigger: "#details",
        start: "top bottom",
        end: "bottom bottom",
        scrub: 1
    },
    left: "75%", // Move back to the right when in details
    ease: "none"
});

// Fade in texts
gsap.utils.toArray('.content-block').forEach((block, i) => {
    // Skip hero since it has initial animation
    if(i === 0) return; 

    gsap.from(block, {
        scrollTrigger: {
            trigger: block,
            start: "top 80%",
        },
        y: 50,
        opacity: 0,
        duration: 1,
        ease: "power3.out"
    });
});
