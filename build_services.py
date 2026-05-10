import os
import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Extract head and nav
head_match = re.search(r'(<!DOCTYPE html>.*?</nav>)', html, re.DOTALL)
if head_match:
    head_nav = head_match.group(1)
    
    # Update navigation links inside head_nav
    # Desktop
    head_nav = head_nav.replace('>Home</a>', ' href="index.html">Home</a>')
    head_nav = head_nav.replace('>Services</a>', ' href="services.html">Services</a>')
    
    # Mobile
    head_nav = head_nav.replace('>→</span> Home</a>', '>→</span> Home</a>').replace('href="#"', 'href="index.html"', 1) # Note: Need to be careful with mobile links regex or simple replace
else:
    head_nav = ""

# Better link replacement for nav
def replace_links(text):
    text = re.sub(r'<a[^>]*>Home</a>', r'<a class="text-gray-300 hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-0 hover:after:scale-x-100 after:transition-transform after:duration-300" href="index.html">Home</a>', text)
    text = re.sub(r'<a[^>]*>Services</a>', r'<a class="text-white hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-100" href="services.html">Services</a>', text)
    return text

if head_match:
    head_nav = head_match.group(1)
    # Simple replace
    head_nav = head_nav.replace('href="#"', 'href="index.html"')
    head_nav = head_nav.replace('href="index.html"', 'href="services.html"', 1) # This isn't safe, I will just manually build it string wise.

with open("index.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

head_acc = []
for line in lines:
    head_acc.append(line)
    if "</nav>" in line:
        break

head_str = "".join(head_acc)

# update Home pointing to index.html and Services pointing to services.html
head_str = head_str.replace('<a class="text-gray-300 hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-0 hover:after:scale-x-100 after:transition-transform after:duration-300" href="#">Home</a>',
                           '<a class="text-gray-300 hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-0 hover:after:scale-x-100 after:transition-transform after:duration-300" href="index.html">Home</a>')

head_str = head_str.replace('<a class="text-gray-300 hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-0 hover:after:scale-x-100 after:transition-transform after:duration-300" href="#">Services</a>',
                           '<a class="text-white hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-100" href="services.html">Services</a>')

head_str = head_str.replace('<a href="#" class="group hover:text-brand-blue transition-colors flex items-center"><span class="text-brand-blue opacity-0 -translate-x-4 transition-all duration-300 group-hover:opacity-100 group-hover:translate-x-0 mr-2">→</span> Home</a>',
                            '<a href="index.html" class="group hover:text-brand-blue transition-colors flex items-center"><span class="text-brand-blue opacity-0 -translate-x-4 transition-all duration-300 group-hover:opacity-100 group-hover:translate-x-0 mr-2">→</span> Home</a>')

head_str = head_str.replace('<a href="#" class="group hover:text-brand-pink transition-colors flex items-center"><span class="text-brand-pink opacity-0 -translate-x-4 transition-all duration-300 group-hover:opacity-100 group-hover:translate-x-0 mr-2">→</span> Services</a>',
                            '<a href="services.html" class="text-brand-pink group transition-colors flex items-center"><span class="text-brand-pink translate-x-0 mr-2">→</span> Services</a>')


footer_acc = []
footer_on = False
for line in lines:
    if "<!-- Footer -->" in line:
        footer_on = True
    if footer_on:
        footer_acc.append(line)

footer_str = "".join(footer_acc)

# Remove garment interactive script from footer_str since it doesn't exist on this page
footer_str = re.sub(r"gsap\.to\('#scroll-garment.*?\n    \}\);\n", "", footer_str, flags=re.DOTALL)

body_content = """
<!-- Hero Section for Services -->
<header id="services-hero" class="relative pt-48 pb-20 flex items-center justify-center overflow-hidden">
    <div class="absolute inset-0 particle-bg opacity-40 pointer-events-none parallax-bg-1"></div>
    <div class="absolute top-0 right-1/4 w-[500px] h-[500px] bg-brand-blue/20 blur-[150px] rounded-full animate-pulse parallax-blob-1"></div>
    
    <div class="container mx-auto px-12 relative z-10 text-center">
        <span class="font-poppins font-bold text-brand-pink mb-4 block tracking-[0.4em] text-sm uppercase">What We Do</span>
        <h1 class="font-poppins font-black text-6xl md:text-8xl text-white mb-8 leading-[1.05] tracking-tight text-shadow-xl">
            CORE <span class="text-gradient">CAPABILITIES</span>
        </h1>
        <p class="font-inter font-light text-gray-300 max-w-3xl mx-auto text-xl leading-relaxed">
            Delivering unparalleled manufacturing scale, precision custom branding, and corporate uniform design. Step inside the future of tech-driven textile production.
        </p>
    </div>
</header>

<!-- Services Details -->
<section class="py-20 z-20 relative">
    <div class="container mx-auto px-12 space-y-40">
        
        <!-- Service 1 -->
        <div class="flex flex-col lg:flex-row items-center gap-16 service-row">
            <div class="lg:w-1/2">
                <div class="w-16 h-16 bg-brand-blue/10 rounded-2xl flex items-center justify-center mb-8 shadow-[0_0_20px_rgba(0,212,255,0.2)]">
                    <span class="material-symbols-outlined text-brand-blue text-4xl" data-icon="factory">factory</span>
                </div>
                <h2 class="font-poppins font-black text-5xl text-white mb-6 tracking-tight">BULK <span class="text-gradient">ORDERS</span></h2>
                <p class="text-gray-400 font-inter text-xl leading-relaxed mb-8">
                    Large scale manufacturing equipped with state-of-the-art machinery ensuring absolute consistency across high-volume demands. We handle complex logistics so you don't have to.
                </p>
                <a href="index.html#contact" class="inline-flex items-center gap-3 text-brand-blue font-poppins font-bold uppercase tracking-widest hover:text-white transition-colors">
                    Start Bulk Order <span class="material-symbols-outlined">arrow_forward</span>
                </a>
            </div>
            <div class="lg:w-1/2">
                <div class="rounded-[2rem] overflow-hidden border border-white/10 glass-panel shadow-2xl relative block-animate">
                    <img src="./assets/bulk_orders.png" alt="Advanced Factory" class="w-full h-[500px] object-cover hover:scale-105 transition-transform duration-[1s]" />
                </div>
            </div>
        </div>

        <!-- Service 2 -->
        <div class="flex flex-col lg:flex-row-reverse items-center gap-16 service-row">
            <div class="lg:w-1/2">
                <div class="w-16 h-16 bg-brand-pink/10 rounded-2xl flex items-center justify-center mb-8 shadow-[0_0_20px_rgba(255,60,172,0.2)]">
                    <span class="material-symbols-outlined text-brand-pink text-4xl" data-icon="branding_watermark">branding_watermark</span>
                </div>
                <h2 class="font-poppins font-black text-5xl text-white mb-6 tracking-tight">CUSTOM <span class="text-gradient">BRANDING</span></h2>
                <p class="text-gray-400 font-inter text-xl leading-relaxed mb-8">
                    Embroider, print, and tag your brand with clinical precision. From woven neck labels to specialized packaging, we ensure your garments carry a premium finishing touch.
                </p>
                <a href="index.html#contact" class="inline-flex items-center gap-3 text-brand-pink font-poppins font-bold uppercase tracking-widest hover:text-white transition-colors">
                    Request Branding <span class="material-symbols-outlined">arrow_forward</span>
                </a>
            </div>
            <div class="lg:w-1/2">
                <div class="rounded-[2rem] overflow-hidden border border-white/10 glass-panel shadow-2xl relative block-animate">
                    <img src="./assets/custom_branding.png" alt="Custom Branding" class="w-full h-[500px] object-cover hover:scale-105 transition-transform duration-[1s]" />
                </div>
            </div>
        </div>

        <!-- Service 3 -->
        <div class="flex flex-col lg:flex-row items-center gap-16 service-row mb-20">
            <div class="lg:w-1/2">
                <div class="w-16 h-16 bg-[#eed6ff]/10 rounded-2xl flex items-center justify-center mb-8 shadow-[0_0_20px_rgba(238,214,255,0.2)]">
                    <span class="material-symbols-outlined text-[#eed6ff] text-4xl" data-icon="school">school</span>
                </div>
                <h2 class="font-poppins font-black text-5xl text-white mb-6 tracking-tight">PREMIUM <span class="text-gradient">UNIFORMS</span></h2>
                <p class="text-gray-400 font-inter text-xl leading-relaxed mb-8">
                    Dedicated uniform manufacturing for schools, medical sectors, and corporate teams. We balance robust durability with cutting-edge professional aesthetics.
                </p>
                <a href="index.html#contact" class="inline-flex items-center gap-3 text-[#eed6ff] font-poppins font-bold uppercase tracking-widest hover:text-white transition-colors">
                    Design Uniforms <span class="material-symbols-outlined">arrow_forward</span>
                </a>
            </div>
            <div class="lg:w-1/2">
                <div class="rounded-[2rem] overflow-hidden border border-white/10 glass-panel shadow-2xl relative block-animate">
                    <img src="./assets/premium_uniforms.png" alt="Premium Uniforms" class="w-full h-[500px] object-cover hover:scale-105 transition-transform duration-[1s]" />
                </div>
            </div>
        </div>

    </div>
</section>
"""

services_html = head_str + "\n" + body_content + "\n" + footer_str

with open("services.html", "w", encoding="utf-8") as f:
    f.write(services_html)

# Now we also need to update index.html to add links to services.html and point its own links properly.
head_str_index = head_str.replace('href="index.html"', 'href="#"') # reset home
head_str_index = head_str_index.replace('href="services.html"', 'href="services.html"') # keep services
head_str_index = head_str_index.replace('text-white hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-100', 'text-gray-300 hover:text-white transition-colors duration-300 relative after:absolute after:bottom-[-4px] after:left-0 after:w-full after:h-0.5 after:bg-brand-blue after:scale-x-0 hover:after:scale-x-100 after:transition-transform after:duration-300') # reset services nav styling 

# Actually, the simplest is just to run regex or manual replace_file_content for index.html. I will do it with multi_replace_file_content in the tool.
