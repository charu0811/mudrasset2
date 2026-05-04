#!/usr/bin/env python3
"""
Script to add dropdown navigation to all service and calculator pages
"""
import os
import re

# Dropdown CSS styles
DROPDOWN_CSS = '''
        /* Dropdown Menu Styles */
        .dropdown {
            position: relative;
        }
        
        .dropdown-menu {
            position: absolute;
            top: 100%;
            left: 0;
            min-width: 250px;
            background: var(--color-bg-card);
            border: 1px solid var(--color-border-light);
            border-radius: var(--radius-md);
            box-shadow: var(--shadow-xl);
            opacity: 0;
            visibility: hidden;
            transform: translateY(-10px);
            transition: var(--transition-fast);
            padding: var(--spacing-sm);
            margin-top: var(--spacing-xs);
            z-index: 1000;
        }
        
        .dropdown:hover .dropdown-menu {
            opacity: 1;
            visibility: visible;
            transform: translateY(0);
        }
        
        .dropdown-menu a {
            display: block;
            padding: var(--spacing-sm) var(--spacing-md);
            color: var(--color-text-secondary);
            border-radius: var(--radius-sm);
            font-size: 14px;
            transition: var(--transition-fast);
        }
        
        .dropdown-menu a::after {
            display: none;
        }
        
        .dropdown-menu a:hover {
            background: var(--color-bg-hover);
            color: var(--color-text-primary);
        }
        
        .dropdown > a::after {
            content: '\\f107';
            font-family: 'Font Awesome 6 Free';
            font-weight: 900;
            margin-left: 6px;
            font-size: 12px;
        }
'''

def add_dropdown_css(content):
    """Add dropdown CSS if not present"""
    if '.dropdown {' not in content:
        # Find the first <style> tag and add after it
        content = re.sub(r'(<style>)', r'\1' + DROPDOWN_CSS, content, count=1)
    return content

def get_dropdown_nav(page_type, depth='../../'):
    """Generate dropdown navigation HTML based on page type"""
    return f'''            <nav>
                <ul class="nav">
                    <li><a href="{depth}index.html">Home</a></li>
                    <li><a href="{depth}about-us.html">About Us</a></li>
                    <li class="dropdown">
                        <a href="{depth}pages/services/portfolio-management.html">Services</a>
                        <div class="dropdown-menu">
                            <a href="{depth}pages/services/portfolio-management.html">
                                <i class="fas fa-chart-line" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Portfolio Management
                            </a>
                            <a href="{depth}pages/services/mutual-funds.html">
                                <i class="fas fa-landmark" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Mutual Funds
                            </a>
                            <a href="{depth}pages/services/financial-planning.html">
                                <i class="fas fa-piggy-bank" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Financial Planning
                            </a>
                            <a href="{depth}pages/services/insurance-planning.html">
                                <i class="fas fa-umbrella" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Insurance Planning
                            </a>
                            <a href="{depth}pages/services/tax-planning.html">
                                <i class="fas fa-calculator" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Tax Planning
                            </a>
                            <a href="{depth}pages/services/retirement-planning.html">
                                <i class="fas fa-chart-pie" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Retirement Planning
                            </a>
                        </div>
                    </li>
                    <li class="dropdown">
                        <a href="{depth}pages/calculators/sip-calculator.html">Calculators</a>
                        <div class="dropdown-menu">
                            <a href="{depth}pages/calculators/sip-calculator.html">
                                <i class="fas fa-chart-line" style="margin-right: 8px; color: var(--color-accent);"></i>
                                SIP Calculator
                            </a>
                            <a href="{depth}pages/calculators/retirement-calculator.html">
                                <i class="fas fa-chart-pie" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Retirement Calculator
                            </a>
                            <a href="{depth}pages/calculators/lumpsum-calculator.html">
                                <i class="fas fa-money-bill-wave" style="margin-right: 8px; color: var(--color-accent);"></i>
                                Lumpsum Calculator
                            </a>
                            <a href="{depth}pages/calculators/emi-calculator.html">
                                <i class="fas fa-calculator" style="margin-right: 8px; color: var(--color-accent);"></i>
                                EMI Calculator
                            </a>
                        </div>
                    </li>
                    <li><a href="{depth}contact.html">Contact</a></li>
                </ul>
            </nav>'''

print("Navigation update script ready!")
print("Run manually for each page type as needed")
