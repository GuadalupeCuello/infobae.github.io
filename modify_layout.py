import re
import os

with open("c:\\Users\\juany\\Desktop\\Guada Trabajo\\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find the main-grid content
main_grid_match = re.search(r'<div class="main-grid">(.*)<!-- Footer -->', content, re.DOTALL)
if main_grid_match:
    main_grid = main_grid_match.group(1)
    
    # We need to extract the parts to build the mobile layout
    carousel = re.search(r'(<section class="featured-carousel-section">.*?</section>\s*<script>.*?</script>)', main_grid, re.DOTALL).group(1)
    sidebar = re.search(r'(<aside class="sidebar">.*?</aside>)', main_grid, re.DOTALL).group(1)
    nav = re.search(r'(<nav class="category-nav">.*?</nav>)', main_grid, re.DOTALL).group(1)
    main_content = re.search(r'(<main class="main-content".*?</main>)', main_grid, re.DOTALL).group(1)
    
    mobile_layout = f"""
        <div class="mobile-layout">
            <div class="left-column" style="display: flex; flex-direction: column;">
                {carousel}
                {sidebar}
                {nav}
                {main_content}
            </div>
        </div>
"""
    
    # Replace the main grid with desktop-layout and append mobile-layout
    new_main_grid = f"""        <div class="desktop-layout">
            <div class="main-grid">{main_grid}</div>
        </div>
{mobile_layout}"""

    new_content = content.replace(f'<div class="main-grid">{main_grid}', new_main_grid)
    
    with open("c:\\Users\\juany\\Desktop\\Guada Trabajo\\index.html", "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Updated index.html successfully.")
else:
    print("Could not find main-grid.")
