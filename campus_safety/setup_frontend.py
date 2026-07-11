import os

# Create templates and subfolders
folders = [
    'templates',
    'templates/student',
    'templates/security',
    'templates/admin_panel',
    'templates/authentication'
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# ----------------- BASE TEMPLATE -----------------
base_html = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}ShieldCampus | Safety & Emergency Response{% endblock %}</title>
    
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    
    <!-- Lucide Icons CDN -->
    <script src="https://unpkg.com/lucide@latest"></script>
    
    <!-- Tailwind Config -->
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        brand: {
                            blue: '#3b82f6',
                            indigo: '#6366f1',
                            red: '#ef4444',
                            green: '#10b981',
                            yellow: '#f59e0b',
                            slate: '#0f172a'
                        }
                    },
                    fontFamily: {
                        sans: ['Outfit', 'Inter', 'sans-serif'],
                    }
                }
            }
        }
    </script>
    
    <!-- Custom Glassmorphism & Animations Styles -->
    <style>
        .glass {
            background: rgba(255, 255, 255, 0.7);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.4);
        }
        .dark .glass {
            background: rgba(15, 23, 42, 0.5);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.05);
        }
        .glass-nav {
            background: rgba(255, 255, 255, 0.8);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
        }
        .dark .glass-nav {
            background: rgba(15, 23, 42, 0.8);
        }
        .glowing-blob {
            filter: blur(80px);
            opacity: 0.15;
            transition: all 0.5s ease;
        }
        .dark .glowing-blob {
            opacity: 0.25;
        }
        .pulse-danger {
            animation: pulse-red 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
        }
        @keyframes pulse-red {
            0%, 100% {
                opacity: 1;
                transform: scale(1);
                box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
            }
            50% {
                opacity: .8;
                transform: scale(0.98);
                box-shadow: 0 0 0 20px rgba(239, 68, 68, 0);
            }
        }
        .animate-slide-in {
            animation: slideIn 0.3s ease-out forwards;
        }
        @keyframes slideIn {
            from {
                transform: translateY(10px);
                opacity: 0;
            }
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }
    </style>
    {% block extra_head %}{% endblock %}
</head>
<body class="bg-slate-50 dark:bg-slate-950 text-slate-800 dark:text-slate-100 font-sans min-h-screen transition-colors duration-300 overflow-x-hidden">
    
    <!-- Glowing background blobs for futuristic UI -->
    <div class="fixed top-0 left-0 w-full h-full pointer-events-none overflow-hidden z-0">
        <div class="glowing-blob absolute top-10 left-10 w-96 h-96 bg-brand-blue rounded-full"></div>
        <div class="glowing-blob absolute bottom-10 right-10 w-96 h-96 bg-brand-indigo rounded-full"></div>
    </div>

    <!-- Toast Notifications Container -->
    <div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-3"></div>

    <script>
        // Setup light/dark mode instantly
        if (localStorage.theme === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
            document.documentElement.classList.add('dark');
        } else {
            document.documentElement.classList.remove('dark');
        }

        // Global functions for Toast Notifications
        function showToast(message, type = 'success') {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            toast.className = `glass flex items-center gap-3 px-5 py-4 rounded-xl shadow-2xl border animate-slide-in max-w-sm`;
            
            let icon = 'info';
            let iconColor = 'text-blue-500';
            if (type === 'success') {
                icon = 'check-circle';
                iconColor = 'text-emerald-500';
            } else if (type === 'danger') {
                icon = 'alert-triangle';
                iconColor = 'text-red-500';
            } else if (type === 'warning') {
                icon = 'alert-circle';
                iconColor = 'text-amber-500';
            }

            toast.innerHTML = `
                <i data-lucide="${icon}" class="${iconColor} w-5 h-5 flex-shrink-0"></i>
                <div class="text-sm font-medium">${message}</div>
                <button onclick="this.parentElement.remove()" class="text-slate-400 hover:text-slate-600 dark:hover:text-white ml-auto">
                    <i data-lucide="x" class="w-4 h-4"></i>
                </button>
            `;
            container.appendChild(toast);
            lucide.createIcons();
            
            // Auto remove after 4 seconds
            setTimeout(() => {
                toast.style.opacity = '0';
                toast.style.transform = 'translateY(10px)';
                toast.style.transition = 'all 0.3s';
                setTimeout(() => toast.remove(), 300);
            }, 4000);
        }
    </script>

    <div class="relative z-10 flex min-h-screen">
        
        <!-- Sidebar Navigation -->
        {% if not hide_navigation %}
            {% include "sidebar.html" %}
        {% endif %}

        <!-- Content Area Wrapper -->
        <div class="flex-1 flex flex-col min-w-0 min-h-screen">
            
            <!-- Navbar -->
            {% if not hide_navigation %}
                {% include "navbar.html" %}
            {% endif %}

            <!-- Main Page Content -->
            <main class="flex-1 p-4 md:p-6 lg:p-8 {% if not hide_navigation %}md:ml-64{% endif %} transition-all duration-300">
                {% block content %}{% endblock %}
            </main>

            <!-- Footer -->
            {% if not hide_navigation %}
                {% include "footer.html" %}
            {% endif %}
        </div>
    </div>

    <!-- Initialize Lucide Icons -->
    <script>
        lucide.createIcons();
    </script>
    
    {% block extra_js %}{% endblock %}
</body>
</html>"""

# Write base.html
with open('templates/base.html', 'w', encoding='utf-8') as f:
    f.write(base_html)

print("Base HTML generated successfully.")
