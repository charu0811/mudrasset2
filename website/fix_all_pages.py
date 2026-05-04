#!/usr/bin/env python3
import re
import os

DROPDOWN_CSS = '''<style>
.dropdown{position:relative;}.dropdown-menu{position:absolute;top:100%;left:0;min-width:250px;background:var(--color-bg-card);border:1px solid var(--color-border-light);border-radius:var(--radius-md);box-shadow:var(--shadow-xl);opacity:0;visibility:hidden;transform:translateY(-10px);transition:var(--transition-fast);padding:var(--spacing-sm);margin-top:var(--spacing-xs);z-index:1000;}.dropdown:hover .dropdown-menu{opacity:1;visibility:visible;transform:translateY(0);}.dropdown-menu a{display:block;padding:var(--spacing-sm) var(--spacing-md);color:var(--color-text-secondary);border-radius:var(--radius-sm);font-size:14px;transition:var(--transition-fast);}.dropdown-menu a::after{display:none;}.dropdown-menu a:hover{background:var(--color-bg-hover);color:var(--color-text-primary);}.dropdown>a::after{content:'\\f107';font-family:'Font Awesome 6 Free';font-weight:900;margin-left:6px;font-size:12px;}
</style>
'''

SERVICE_DROPDOWN_NAV = '''                <ul class="nav">
                    <li><a href="../../index.html">Home</a></li>
                    <li><a href="../../about-us.html">About Us</a></li>
                    <li class="dropdown">
                        <a href="portfolio-management.html">Services</a>
                        <div class="dropdown-menu">
                            <a href="portfolio-management.html"><i class="fas fa-chart-line" style="margin-right:8px;color:var(--color-accent);"></i>Portfolio Management</a>
                            <a href="mutual-funds.html"><i class="fas fa-landmark" style="margin-right:8px;color:var(--color-accent);"></i>Mutual Funds</a>
                            <a href="financial-planning.html"><i class="fas fa-piggy-bank" style="margin-right:8px;color:var(--color-accent);"></i>Financial Planning</a>
                            <a href="insurance-planning.html"><i class="fas fa-umbrella" style="margin-right:8px;color:var(--color-accent);"></i>Insurance Planning</a>
                            <a href="tax-planning.html"><i class="fas fa-calculator" style="margin-right:8px;color:var(--color-accent);"></i>Tax Planning</a>
                            <a href="retirement-planning.html"><i class="fas fa-chart-pie" style="margin-right:8px;color:var(--color-accent);"></i>Retirement Planning</a>
                        </div>
                    </li>
                    <li class="dropdown">
                        <a href="../calculators/sip-calculator.html">Calculators</a>
                        <div class="dropdown-menu">
                            <a href="../calculators/sip-calculator.html"><i class="fas fa-chart-line" style="margin-right:8px;color:var(--color-accent);"></i>SIP Calculator</a>
                            <a href="../calculators/retirement-calculator.html"><i class="fas fa-chart-pie" style="margin-right:8px;color:var(--color-accent);"></i>Retirement Calculator</a>
                            <a href="../calculators/lumpsum-calculator.html"><i class="fas fa-money-bill-wave" style="margin-right:8px;color:var(--color-accent);"></i>Lumpsum Calculator</a>
                            <a href="../calculators/emi-calculator.html"><i class="fas fa-calculator" style="margin-right:8px;color:var(--color-accent);"></i>EMI Calculator</a>
                        </div>
                    </li>
                    <li><a href="../../contact.html">Contact</a></li>
                </ul>'''

CALC_DROPDOWN_NAV = '''                <ul class="nav">
                    <li><a href="../../index.html">Home</a></li>
                    <li><a href="../../about-us.html">About Us</a></li>
                    <li class="dropdown">
                        <a href="../services/portfolio-management.html">Services</a>
                        <div class="dropdown-menu">
                            <a href="../services/portfolio-management.html"><i class="fas fa-chart-line" style="margin-right:8px;color:var(--color-accent);"></i>Portfolio Management</a>
                            <a href="../services/mutual-funds.html"><i class="fas fa-landmark" style="margin-right:8px;color:var(--color-accent);"></i>Mutual Funds</a>
                            <a href="../services/financial-planning.html"><i class="fas fa-piggy-bank" style="margin-right:8px;color:var(--color-accent);"></i>Financial Planning</a>
                            <a href="../services/insurance-planning.html"><i class="fas fa-umbrella" style="margin-right:8px;color:var(--color-accent);"></i>Insurance Planning</a>
                            <a href="../services/tax-planning.html"><i class="fas fa-calculator" style="margin-right:8px;color:var(--color-accent);"></i>Tax Planning</a>
                            <a href="../services/retirement-planning.html"><i class="fas fa-chart-pie" style="margin-right:8px;color:var(--color-accent);"></i>Retirement Planning</a>
                        </div>
                    </li>
                    <li class="dropdown">
                        <a href="sip-calculator.html">Calculators</a>
                        <div class="dropdown-menu">
                            <a href="sip-calculator.html"><i class="fas fa-chart-line" style="margin-right:8px;color:var(--color-accent);"></i>SIP Calculator</a>
                            <a href="retirement-calculator.html"><i class="fas fa-chart-pie" style="margin-right:8px;color:var(--color-accent);"></i>Retirement Calculator</a>
                            <a href="lumpsum-calculator.html"><i class="fas fa-money-bill-wave" style="margin-right:8px;color:var(--color-accent);"></i>Lumpsum Calculator</a>
                            <a href="emi-calculator.html"><i class="fas fa-calculator" style="margin-right:8px;color:var(--color-accent);"></i>EMI Calculator</a>
                        </div>
                    </li>
                    <li><a href="../../contact.html">Contact</a></li>
                </ul>'''

OLD_NAV = re.compile(r'<ul class="nav">.*?</ul>', re.DOTALL)

# Service pages
service_files = [
    'pages/services/financial-planning.html',
    'pages/services/insurance-planning.html',
    'pages/services/tax-planning.html',
    'pages/services/retirement-planning.html'
]

calc_files = [
    'pages/calculators/sip-calculator.html',
    'pages/calculators/retirement-calculator.html',
    'pages/calculators/lumpsum-calculator.html',
    'pages/calculators/emi-calculator.html'
]

count = 0

for f in service_files:
    if os.path.exists(f):
        with open(f, 'r') as file:
            content = file.read()
        
        # Add dropdown CSS if not present
        if '.dropdown{' not in content:
            content = content.replace('</head>', DROPDOWN_CSS + '\n</head>')
        
        # Replace nav
        content = OLD_NAV.sub(SERVICE_DROPDOWN_NAV, content)
        
        with open(f, 'w') as file:
            file.write(content)
        count += 1
        print(f"✓ Updated {f}")

for f in calc_files:
    if os.path.exists(f):
        with open(f, 'r') as file:
            content = file.read()
        
        # Add dropdown CSS if not present
        if '.dropdown{' not in content:
            content = content.replace('</head>', DROPDOWN_CSS + '\n</head>')
        
        # Replace nav
        content = OLD_NAV.sub(CALC_DROPDOWN_NAV, content)
        
        with open(f, 'w') as file:
            file.write(content)
        count += 1
        print(f"✓ Updated {f}")

print(f"\n✅ Total files updated: {count}")
