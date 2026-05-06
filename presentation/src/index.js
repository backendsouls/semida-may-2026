import Reveal from 'reveal.js';
import Markdown from 'reveal.js/plugin/markdown';
import Highlight from 'reveal.js/plugin/highlight';
import { animate, createTimeline } from 'animejs';

import 'reveal.js/reset.css';
import 'reveal.js/reveal.css';
import 'reveal.js/theme/black.css';
import 'reveal.js/plugin/highlight/monokai.css';
import './style.css';

const slideFiles = import.meta.glob('../slides/**/*.md', { query: '?url', eager: true });

async function initPresentation() {
    const lang = localStorage.getItem('presentation-lang') || 'en';
    const container = document.getElementById('slides-container');
    container.innerHTML = ''; 

    // Filter and sort slides for the selected language
    const sortedPaths = Object.keys(slideFiles)
        .filter(path => path.includes(`/slides/${lang}/`))
        .sort();

    for (const path of sortedPaths) {
        const url = slideFiles[path].default;
        const section = document.createElement('section');
        section.setAttribute('data-markdown', url);
        section.setAttribute('data-separator', '^\n---\n$');
        section.setAttribute('data-separator-vertical', '^\n--\n$');
        container.appendChild(section);
    }

    let deck = new Reveal({
        plugins: [Markdown, Highlight],
        hash: true,
        width: 960,
        height: 700,
        margin: 0.1,
        minScale: 0.2,
        maxScale: 2.0,
        center: true,
        slideNumber: (slide) => {
            const h = Reveal.getIndices(slide).h + 1;
            const v = Reveal.getIndices(slide).v + 1;
            // Only show vertical number if it's a vertical stack or if v > 1
            // But to follow 1.1, 1.2 precisely for vertical topics:
            const isVertical = slide.parentElement.classList.contains('stack');
            return isVertical ? `${h}.${v}` : `${h}`;
        }
    });

    const triggerAnimation = (slide) => {
        const check = () => {
            const root = slide.querySelector('#medallion-html-container');
            if (root) {
                runMedallionAnimation(slide);
            } else {
                // Retry in case markdown hasn't finished rendering
                setTimeout(check, 100);
            }
        };
        check();
    };

    deck.on('slidechanged', event => triggerAnimation(event.currentSlide));
    deck.on('ready', event => triggerAnimation(event.currentSlide));

    deck.initialize();
}

window.switchLanguage = (lang) => {
    localStorage.setItem('presentation-lang', lang);
    window.location.reload();
};

initPresentation();

function runMedallionAnimation(slide) {
    const getEl = (sel) => slide.querySelector(sel);
    const getAll = (sel) => Array.from(slide.querySelectorAll(sel));
    
    const targets = {
        gov: getEl('#governance-bar'),
        sources: getEl('#sources-box'),
        consumers: getEl('#consumers-box'),
        tiers: getAll('.tier-circle'),
        arrows: getAll('.arrow, .arrow-small')
    };

    if (!targets.gov) return;

    // Reset opacities using Anime
    const allItems = [targets.gov, targets.sources, targets.consumers, ...targets.tiers, ...targets.arrows];
    animate(allItems, { opacity: 0, duration: 0 });

    const tl = createTimeline({
        defaults: { easing: 'outExpo', duration: 700 }
    });

    tl.add(targets.gov, {
        opacity: [0, 1],
        y: [30, 0],
        delay: 200
    })
    .add(targets.sources, {
        opacity: [0, 1],
        x: [-30, 0]
    }, '-=500')
    .add(targets.arrows[0], { opacity: [0, 1] })
    .add(targets.tiers[0], {
        opacity: [0, 1],
        scale: [0.6, 1]
    }, '-=500')
    .add(targets.arrows[1], { opacity: [0, 1] })
    .add(targets.tiers[1], {
        opacity: [0, 1],
        scale: [0.6, 1]
    }, '-=500')
    .add(targets.arrows[2], { opacity: [0, 1] })
    .add(targets.tiers[2], {
        opacity: [0, 1],
        scale: [0.6, 1]
    }, '-=500')
    .add(targets.arrows[3], { opacity: [0, 1] })
    .add(targets.consumers, {
        opacity: [0, 1],
        x: [30, 0]
    }, '-=500');
}

initPresentation();
