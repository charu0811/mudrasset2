#!/bin/bash

# Script to add dropdown menus to all service and calculator pages

echo "Adding dropdown menus to all pages..."

# List of files to update (excluding portfolio-management.html and mutual-funds.html which are already done)
FILES=(
    "pages/services/financial-planning.html"
    "pages/services/insurance-planning.html"
    "pages/services/tax-planning.html"
    "pages/services/retirement-planning.html"
    "pages/calculators/sip-calculator.html"
    "pages/calculators/retirement-calculator.html"
    "pages/calculators/lumpsum-calculator.html"
    "pages/calculators/emi-calculator.html"
)

for file in "${FILES[@]}"; do
    echo "Processing $file..."
    
    # Check if file exists
    if [ ! -f "$file" ]; then
        echo "  File not found: $file"
        continue
    fi
    
    # Create backup
    cp "$file" "$file.bak"
    
    # Add dropdown CSS if not present
    if ! grep -q ".dropdown {" "$file"; then
        sed -i '' 's|</head>|<style>.dropdown{position:relative;}.dropdown-menu{position:absolute;top:100%;left:0;min-width:250px;background:var(--color-bg-card);border:1px solid var(--color-border-light);border-radius:var(--radius-md);box-shadow:var(--shadow-xl);opacity:0;visibility:hidden;transform:translateY(-10px);transition:var(--transition-fast);padding:var(--spacing-sm);margin-top:var(--spacing-xs);z-index:1000;}.dropdown:hover .dropdown-menu{opacity:1;visibility:visible;transform:translateY(0);}.dropdown-menu a{display:block;padding:var(--spacing-sm) var(--spacing-md);color:var(--color-text-secondary);border-radius:var(--radius-sm);font-size:14px;transition:var(--transition-fast);}.dropdown-menu a::after{display:none;}.dropdown-menu a:hover{background:var(--color-bg-hover);color:var(--color-text-primary);}.dropdown>a::after{content:"\\f107";font-family:"Font Awesome 6 Free";font-weight:900;margin-left:6px;font-size:12px;}</style>\n</head>|' "$file"
    fi
    
    echo "  ✓ Dropdown CSS added"
done

echo ""
echo "All files processed!"
echo "Backup files created with .bak extension"
