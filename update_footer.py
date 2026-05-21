import os
import glob
import re

dir_path = r'c:\Users\HARSIMRAN KAUR\Desktop\project.js\new.js'
html_files = glob.glob(os.path.join(dir_path, '*.html'))

new_footer = '''<footer>
  <div class="footer-accordion">
    <div class="accordion-item">
      <div class="accordion-row">Shop <span>+</span></div>
      <div class="accordion-content">
        <a href="shop.html">All Products</a>
        <a href="bestsellers.html">Bestsellers</a>
      </div>
    </div>
    <div class="accordion-item">
      <div class="accordion-row">Quick Links <span>+</span></div>
      <div class="accordion-content">
        <a href="#">About Us</a>
        <a href="feedback.html">Feedback</a>
      </div>
    </div>
    <div class="accordion-item">
      <div class="accordion-row">Support <span>+</span></div>
      <div class="accordion-content">
        <a href="#">FAQ</a>
        <a href="#">Shipping</a>
      </div>
    </div>
    <div class="accordion-item" style="border-bottom: 1px solid rgba(0,0,0,0.1);">
      <div class="accordion-row">Connect <span>+</span></div>
      <div class="accordion-content">
        <a href="#">Instagram</a>
        <a href="#">TikTok</a>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="footer-logo-text">AUREVIA</div>
    <div class="footer-copy">All Rights Reserved</div>
    <div class="footer-handle">@aurevia</div>
  </div>
  <button class="scroll-top-btn" onclick="window.scrollTo({top: 0, behavior: 'smooth'})">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="18 15 12 9 6 15"></polyline></svg>
  </button>
  <script>
    document.querySelectorAll('.accordion-row').forEach(row => {
      row.addEventListener('click', () => {
        const content = row.nextElementSibling;
        const span = row.querySelector('span');
        if (content.style.maxHeight) {
          content.style.maxHeight = null;
          span.innerText = '+';
        } else {
          content.style.maxHeight = content.scrollHeight + "px";
          span.innerText = '-';
        }
      });
    });
  </script>
</footer>'''

footer_pattern = re.compile(r'<footer.*?</footer>', re.DOTALL)

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if '<footer' in content:
        new_content = footer_pattern.sub(new_footer, content)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
print("Successfully updated all HTML files with the interactive footer.")
