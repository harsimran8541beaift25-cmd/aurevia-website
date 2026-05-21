import os
import glob
import re

dir_path = r'c:\Users\HARSIMRAN KAUR\Desktop\project.js\new.js'
html_files = glob.glob(os.path.join(dir_path, '*.html'))

new_nav = '''<nav class="hocl-nav">
  <div class="nav-left">
    <a href="shop.html">Shop</a> <span class="nav-divider">|</span>
    <a href="feedback.html">Feedback</a> <span class="nav-divider">|</span>
    <a href="#">Contact</a> <span class="nav-divider">|</span>
    <a href="#">Store Locator</a>
  </div>
  <div class="logo" onclick="window.location.href=\'index.html\'">AUREVIA</div>
  <div class="nav-right">
    <a href="#" class="nav-icon">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
    </a>
    <a href="cart.html">Cart</a>
    <a href="cart.html" class="nav-icon">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line><path d="M16 10a4 4 0 0 1-8 0"></path></svg>
      <span id="cart-count-nav">0</span>
    </a>
  </div>
</nav>'''

nav_pattern = re.compile(r'<nav class="hocl-nav">.*?</nav>', re.DOTALL)
old_nav_pattern = re.compile(r'<nav>.*?</nav>', re.DOTALL)

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if we need to insert Google fonts links for Playfair Display if not present
    if 'Playfair' not in content:
        fonts_link = '<link href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,600&display=swap" rel="stylesheet">\n</head>'
        content = content.replace('</head>', fonts_link)
        
    if '<nav class="hocl-nav">' in content:
        new_content = nav_pattern.sub(new_nav, content)
    else:
        new_content = old_nav_pattern.sub(new_nav, content)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
print("Successfully updated all HTML files.")
