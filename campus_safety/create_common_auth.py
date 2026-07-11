import os

# Ensure directories exist
os.makedirs('templates', exist_ok=True)
os.makedirs('templates/authentication', exist_ok=True)

# ----------------- NAVBAR -----------------
navbar_html = """<!-- Top Navbar -->
<header class="sticky top-0 z-20 flex h-16 w-full items-center justify-between border-b border-slate-200/50 dark:border-slate-800/50 bg-white/70 dark:bg-slate-900/70 backdrop-blur-md px-4 md:px-6 transition-all duration-300 md:pl-72">
    <!-- Left: Hamburger Toggle & Breadcrumb -->
    <div class="flex items-center gap-4">
        <button onclick="toggleSidebar()" class="p-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 md:hidden focus:outline-none">
            <i data-lucide="menu" class="w-6 h-6"></i>
        </button>
        <div class="hidden sm:flex items-center gap-2 text-sm text-slate-500 dark:text-slate-400">
            <span class="font-medium text-slate-800 dark:text-slate-200">
                {% if '/student/' in request.path %}Student Portal{% elif '/security/' in request.path %}Security Portal{% elif '/admin-panel/' in request.path %}Admin Panel{% else %}ShieldCampus{% endif %}
            </span>
            <i data-lucide="chevron-right" class="w-3.5 h-3.5"></i>
            <span class="capitalize text-blue-600 dark:text-blue-400 font-semibold" id="navbar-page-title">
                Dashboard
            </span>
        </div>
    </div>

    <!-- Right: Search, Theme, Notifications, Profile -->
    <div class="flex items-center gap-3">
        <!-- Search bar -->
        <div class="relative hidden md:block">
            <input type="text" placeholder="Search..." class="w-60 px-4 py-1.5 pl-10 rounded-lg text-sm bg-slate-100 dark:bg-slate-800 border-none outline-none focus:ring-2 focus:ring-blue-500 text-slate-700 dark:text-slate-200 transition-all">
            <i data-lucide="search" class="absolute left-3.5 top-2.5 w-4 h-4 text-slate-400"></i>
        </div>

        <!-- Dark/Light Mode -->
        <button onclick="toggleTheme()" class="p-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-600 dark:text-slate-300 transition-colors">
            <i data-lucide="sun" class="w-5 h-5 hidden dark:block"></i>
            <i data-lucide="moon" class="w-5 h-5 block dark:hidden"></i>
        </button>

        <!-- Notifications Bell -->
        <div class="relative">
            <button onclick="toggleNotifications()" class="p-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-600 dark:text-slate-300 relative transition-colors">
                <i data-lucide="bell" class="w-5 h-5"></i>
                <span class="absolute top-1.5 right-1.5 w-2.5 h-2.5 bg-red-500 rounded-full animate-ping"></span>
                <span class="absolute top-1.5 right-1.5 w-2.5 h-2.5 bg-red-500 rounded-full"></span>
            </button>
            
            <!-- Notifications Dropdown -->
            <div id="notifications-dropdown" class="hidden absolute right-0 mt-3 w-80 glass rounded-2xl shadow-2xl border border-slate-200 dark:border-slate-800 overflow-hidden z-30 transition-all duration-300">
                <div class="p-4 border-b border-slate-200 dark:border-slate-800 flex justify-between items-center">
                    <h3 class="font-semibold text-sm">Recent Alerts</h3>
                    <a href="#" class="text-xs text-blue-500 hover:underline">Mark all read</a>
                </div>
                <div class="divide-y divide-slate-100 dark:divide-slate-800 max-h-60 overflow-y-auto">
                    <div class="p-4 flex gap-3 hover:bg-slate-50 dark:hover:bg-slate-800/40 transition-colors">
                        <span class="w-2.5 h-2.5 bg-red-500 rounded-full mt-1.5 flex-shrink-0 animate-pulse"></span>
                        <div>
                            <p class="text-xs font-semibold text-red-500">SOS Alert Raised</p>
                            <p class="text-xs text-slate-500 dark:text-slate-400 mt-0.5">Student John Doe raised a medical emergency at Science Block.</p>
                            <span class="text-[10px] text-slate-400">2 mins ago</span>
                        </div>
                    </div>
                    <div class="p-4 flex gap-3 hover:bg-slate-50 dark:hover:bg-slate-800/40 transition-colors">
                        <span class="w-2.5 h-2.5 bg-amber-500 rounded-full mt-1.5 flex-shrink-0"></span>
                        <div>
                            <p class="text-xs font-semibold text-amber-500">Suspicious Activity Report</p>
                            <p class="text-xs text-slate-500 dark:text-slate-400 mt-0.5">A new report was filed regarding suspicious activity near Parking Lot B.</p>
                            <span class="text-[10px] text-slate-400">1 hour ago</span>
                        </div>
                    </div>
                </div>
                <div class="p-3 bg-slate-50 dark:bg-slate-900/60 border-t border-slate-200 dark:border-slate-800 text-center">
                    <a href="{% if '/student/' in request.path %}/student/notifications/{% elif '/security/' in request.path %}/security/notifications/{% else %}/admin-panel/dashboard/{% endif %}" class="text-xs font-semibold text-blue-500 hover:underline">View All Notifications</a>
                </div>
            </div>
        </div>

        <!-- Profile Dropdown -->
        <div class="relative">
            <button onclick="toggleProfileMenu()" class="flex items-center gap-2 focus:outline-none">
                <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=256&auto=format&fit=crop" alt="User Profile" class="w-8 h-8 rounded-full border border-blue-500/50 object-cover shadow-md shadow-blue-500/10">
                <div class="hidden lg:block text-left">
                    <p class="text-xs font-bold leading-none text-slate-800 dark:text-slate-200">Alex Carter</p>
                    <p class="text-[10px] text-slate-400 uppercase font-semibold mt-0.5">
                        {% if '/student/' in request.path %}Student{% elif '/security/' in request.path %}Security{% elif '/admin-panel/' in request.path %}Admin{% else %}User{% endif %}
                    </p>
                </div>
                <i data-lucide="chevron-down" class="w-4 h-4 text-slate-400"></i>
            </button>

            <!-- Profile Dropdown Menu -->
            <div id="profile-dropdown" class="hidden absolute right-0 mt-3 w-48 glass rounded-xl shadow-2xl border border-slate-200 dark:border-slate-800 py-1 z-30 transition-all duration-300">
                <a href="{% if '/student/' in request.path %}/student/profile/{% elif '/security/' in request.path %}/security/profile/{% else %}/admin-panel/profile/{% endif %}" class="flex items-center gap-2 px-4 py-2 text-sm text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800/50">
                    <i data-lucide="user" class="w-4 h-4"></i> Profile
                </a>
                <a href="{% if '/student/' in request.path %}/student/settings/{% elif '/security/' in request.path %}/security/settings/{% else %}/admin-panel/settings/{% endif %}" class="flex items-center gap-2 px-4 py-2 text-sm text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800/50">
                    <i data-lucide="settings" class="w-4 h-4"></i> Settings
                </a>
                <hr class="border-slate-200 dark:border-slate-800 my-1">
                <a href="/auth/login/" class="flex items-center gap-2 px-4 py-2 text-sm text-red-500 hover:bg-red-50 dark:hover:bg-red-950/20">
                    <i data-lucide="log-out" class="w-4 h-4"></i> Log Out
                </a>
            </div>
        </div>
    </div>
</header>

<script>
    // Set page title in Navbar based on current URL path
    document.addEventListener("DOMContentLoaded", () => {
        const path = window.location.pathname.replace(/\/$/, "");
        const parts = path.split("/");
        const lastPart = parts[parts.length - 1];
        if (lastPart && lastPart !== "student" && lastPart !== "security" && lastPart !== "admin-panel") {
            const friendlyName = lastPart.replace(/_/g, " ").replace(/-/g, " ");
            document.getElementById("navbar-page-title").innerText = friendlyName;
        }
    });

    function toggleTheme() {
        const isDark = document.documentElement.classList.toggle('dark');
        localStorage.theme = isDark ? 'dark' : 'light';
        showToast(`Theme switched to ${isDark ? 'Dark' : 'Light'} Mode`, 'info');
    }

    function toggleNotifications() {
        const dropdown = document.getElementById('notifications-dropdown');
        const profileDropdown = document.getElementById('profile-dropdown');
        if (profileDropdown) profileDropdown.classList.add('hidden');
        dropdown.classList.toggle('hidden');
    }

    function toggleProfileMenu() {
        const dropdown = document.getElementById('profile-dropdown');
        const notifDropdown = document.getElementById('notifications-dropdown');
        if (notifDropdown) notifDropdown.classList.add('hidden');
        dropdown.classList.toggle('hidden');
    }

    // Close dropdowns on outside click
    window.addEventListener('click', function(e) {
        const notif = document.getElementById('notifications-dropdown');
        const profile = document.getElementById('profile-dropdown');
        if (notif && !notif.contains(e.target) && !e.target.closest('[onclick="toggleNotifications()"]')) {
            notif.classList.add('hidden');
        }
        if (profile && !profile.contains(e.target) && !e.target.closest('[onclick="toggleProfileMenu()"]')) {
            profile.classList.add('hidden');
        }
    });
</script>
"""

# Write navbar.html
with open('templates/navbar.html', 'w', encoding='utf-8') as f:
    f.write(navbar_html)

# ----------------- SIDEBAR -----------------
sidebar_html = """<!-- Sidebar -->
<aside id="sidebar" class="fixed inset-y-0 left-0 w-64 z-30 bg-slate-900 border-r border-slate-800/80 transform -translate-x-full md:translate-x-0 transition-transform duration-300 ease-in-out flex flex-col justify-between">
    <div>
        <!-- Logo Header -->
        <div class="h-16 flex items-center gap-3 px-6 border-b border-slate-800/80 bg-slate-950/40">
            <div class="w-8 h-8 rounded-lg bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <i data-lucide="shield" class="w-5 h-5 text-white"></i>
            </div>
            <div>
                <h1 class="font-extrabold text-white text-lg tracking-tight leading-none">ShieldCampus</h1>
                <span class="text-[9px] text-blue-400 font-bold uppercase tracking-wider">Safety Hub</span>
            </div>
            <!-- Mobile Close Button -->
            <button onclick="toggleSidebar()" class="md:hidden ml-auto text-slate-400 hover:text-white">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
        </div>

        <!-- Sidebar Navigation List -->
        <nav class="p-4 space-y-1 overflow-y-auto max-h-[calc(100vh-12rem)]">
            
            <!-- Dynamic Portal Links -->
            {% if '/student/' in request.path %}
                <p class="px-3 text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-2">Student Panel</p>
                <a href="/student/dashboard/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/dashboard/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="layout-dashboard" class="w-4 h-4"></i> Dashboard
                </a>
                <a href="/student/sos/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-bold transition-all bg-red-500/10 hover:bg-red-500/20 text-red-400 border border-red-500/20 animate-pulse my-2">
                    <i data-lucide="alert-octagon" class="w-4 h-4 text-red-500"></i> EMERGENCY SOS
                </a>
                <a href="/student/report/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/report/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="megaphone" class="w-4 h-4"></i> Report Incident
                </a>
                <a href="/student/location/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/location/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="map-pin" class="w-4 h-4"></i> Live Location
                </a>
                <a href="/student/risk-detection/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/risk-detection/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="brain" class="w-4 h-4"></i> AI Risk Detection
                </a>
                <a href="/student/contacts/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/contacts/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="phone-call" class="w-4 h-4"></i> Emergency Contacts
                </a>
                <a href="/student/notifications/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/notifications/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="bell" class="w-4 h-4"></i> Notifications
                </a>
                <p class="px-3 text-[10px] font-bold text-slate-500 uppercase tracking-widest mt-4 mb-2">Academic & Career</p>
                <a href="/student/career-guidance/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/career-guidance/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="compass" class="w-4 h-4"></i> Career Guidance
                </a>
                <a href="/student/jobs/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/jobs/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="briefcase" class="w-4 h-4"></i> Jobs Portal
                </a>
                <a href="/student/scholarships/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/student/scholarships/' in request.path %}bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="graduation-cap" class="w-4 h-4"></i> Scholarships
                </a>
            {% elif '/security/' in request.path %}
                <p class="px-3 text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-2">Security Portal</p>
                <a href="/security/dashboard/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/dashboard/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="layout-dashboard" class="w-4 h-4"></i> Dashboard
                </a>
                <a href="/security/requests/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/requests/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="alert-octagon" class="w-4 h-4"></i> SOS Requests
                </a>
                <a href="/security/reports/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/reports/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="megaphone" class="w-4 h-4"></i> Incident Reports
                </a>
                <a href="/security/tracking/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/tracking/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="map-pin" class="w-4 h-4"></i> Live Tracking
                </a>
                <a href="/security/students/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/students/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="users" class="w-4 h-4"></i> Student Directory
                </a>
                <a href="/security/analytics/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/analytics/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="trending-up" class="w-4 h-4"></i> Analytics
                </a>
                <a href="/security/notifications/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/security/notifications/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="bell" class="w-4 h-4"></i> Notifications
                </a>
            {% elif '/admin-panel/' in request.path %}
                <p class="px-3 text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-2">Admin Panel</p>
                <a href="/admin-panel/dashboard/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/dashboard/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="layout-dashboard" class="w-4 h-4"></i> Dashboard
                </a>
                <a href="/admin-panel/users/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/users/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="users-2" class="w-4 h-4"></i> Users Directory
                </a>
                <a href="/admin-panel/students/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/students/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="graduation-cap" class="w-4 h-4"></i> Students List
                </a>
                <a href="/admin-panel/security-staff/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/security-staff/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="shield" class="w-4 h-4"></i> Security Staff
                </a>
                <a href="/admin-panel/incidents/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/incidents/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="file-warning" class="w-4 h-4"></i> Incidents Log
                </a>
                <a href="/admin-panel/emergency-alerts/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/emergency-alerts/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="alert-octagon" class="w-4 h-4"></i> Emergency Alerts
                </a>
                <a href="/admin-panel/careers/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/careers/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="briefcase" class="w-4 h-4"></i> Careers Admin
                </a>
                <a href="/admin-panel/scholarships/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/scholarships/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="award" class="w-4 h-4"></i> Scholarships Admin
                </a>
                <a href="/admin-panel/reports/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/reports/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="file-text" class="w-4 h-4"></i> Export Reports
                </a>
                <a href="/admin-panel/analytics/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-all {% if '/admin-panel/analytics/' in request.path %}bg-gradient-to-r from-indigo-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20{% else %}text-slate-400 hover:text-slate-200 hover:bg-slate-800/50{% endif %}">
                    <i data-lucide="pie-chart" class="w-4 h-4"></i> System Analytics
                </a>
            {% else %}
                <p class="px-3 text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-2">Gateways</p>
                <a href="/auth/login/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium text-slate-400 hover:text-slate-200 hover:bg-slate-800/50">
                    <i data-lucide="log-in" class="w-4 h-4"></i> Login Page
                </a>
                <a href="/student/dashboard/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium text-slate-400 hover:text-slate-200 hover:bg-slate-800/50">
                    <i data-lucide="graduation-cap" class="w-4 h-4"></i> Student Portal
                </a>
                <a href="/security/dashboard/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium text-slate-400 hover:text-slate-200 hover:bg-slate-800/50">
                    <i data-lucide="shield" class="w-4 h-4"></i> Security Portal
                </a>
                <a href="/admin-panel/dashboard/" class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium text-slate-400 hover:text-slate-200 hover:bg-slate-800/50">
                    <i data-lucide="user-cog" class="w-4 h-4"></i> Admin Panel
                </a>
            {% endif %}
        </nav>
    </div>

    <!-- Sidebar Bottom Profile Section -->
    <div class="p-4 border-t border-slate-800/80 bg-slate-950/20">
        <div class="flex items-center gap-3 mb-3">
            <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=256&auto=format&fit=crop" alt="User Profile" class="w-10 h-10 rounded-full border border-blue-500/40 object-cover">
            <div>
                <p class="text-sm font-bold text-white">Alex Carter</p>
                <p class="text-[10px] text-slate-400 uppercase tracking-wider font-semibold">
                    {% if '/student/' in request.path %}Student{% elif '/security/' in request.path %}Security{% elif '/admin-panel/' in request.path %}Admin{% else %}Guest{% endif %}
                </p>
            </div>
        </div>
        <a href="/auth/login/" class="flex items-center justify-center gap-2 w-full px-3 py-2 rounded-xl text-xs font-semibold text-red-400 hover:text-red-300 bg-red-950/20 border border-red-500/10 hover:bg-red-950/40 transition-all">
            <i data-lucide="log-out" class="w-3.5 h-3.5"></i> Sign Out
        </a>
    </div>
</aside>

<script>
    function toggleSidebar() {
        const sidebar = document.getElementById('sidebar');
        sidebar.classList.toggle('-translate-x-full');
    }
</script>
"""

# Write sidebar.html
with open('templates/sidebar.html', 'w', encoding='utf-8') as f:
    f.write(sidebar_html)

# ----------------- FOOTER -----------------
footer_html = """<!-- Footer -->
<footer class="border-t border-slate-200/50 dark:border-slate-800/50 bg-white/40 dark:bg-slate-900/20 backdrop-blur-md px-4 py-6 text-center text-xs text-slate-400 md:ml-64 transition-all duration-300">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
        <p>&copy; 2026 ShieldCampus Inc. All rights reserved.</p>
        <div class="flex gap-4">
            <a href="#" class="hover:text-blue-500 transition-colors">Privacy Policy</a>
            <a href="#" class="hover:text-blue-500 transition-colors">Terms of Service</a>
            <a href="#" class="hover:text-blue-500 transition-colors">Help Desk</a>
        </div>
    </div>
</footer>
"""

# Write footer.html
with open('templates/footer.html', 'w', encoding='utf-8') as f:
    f.write(footer_html)

# ----------------- AUTHENTICATION: LOGIN -----------------
login_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Login{% endblock %}
{% block content %}
<div class="min-h-[80vh] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 glass p-8 rounded-3xl shadow-2xl border border-white/20 dark:border-slate-800/80 relative overflow-hidden">
        
        <!-- Glowing card design element -->
        <div class="absolute -top-12 -left-12 w-24 h-24 bg-blue-500/10 rounded-full blur-xl"></div>
        <div class="absolute -bottom-12 -right-12 w-24 h-24 bg-indigo-500/10 rounded-full blur-xl"></div>

        <div class="text-center">
            <div class="mx-auto h-12 w-12 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <i data-lucide="shield" class="w-6 h-6 text-white"></i>
            </div>
            <h2 class="mt-6 text-3xl font-extrabold text-slate-900 dark:text-white">Welcome back</h2>
            <p class="mt-2 text-sm text-slate-500 dark:text-slate-400">
                Or <a href="/auth/register/" class="font-bold text-blue-500 hover:text-blue-400">create a new account</a>
            </p>
        </div>

        <form class="mt-8 space-y-6" action="/student/dashboard/" method="GET" id="login-form">
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-2">Select Portal Role</label>
                    <div class="grid grid-cols-3 gap-2">
                        <label class="flex flex-col items-center justify-center p-3 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/50 dark:bg-slate-900/50 hover:bg-slate-100 dark:hover:bg-slate-800/30 cursor-pointer transition-all">
                            <input type="radio" name="role" value="student" checked class="sr-only" onchange="updateFormAction(this.value)">
                            <i data-lucide="graduation-cap" class="w-5 h-5 text-blue-500 mb-1"></i>
                            <span class="text-[10px] font-bold text-slate-700 dark:text-slate-300">Student</span>
                        </label>
                        <label class="flex flex-col items-center justify-center p-3 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/50 dark:bg-slate-900/50 hover:bg-slate-100 dark:hover:bg-slate-800/30 cursor-pointer transition-all">
                            <input type="radio" name="role" value="security" class="sr-only" onchange="updateFormAction(this.value)">
                            <i data-lucide="shield" class="w-5 h-5 text-indigo-500 mb-1"></i>
                            <span class="text-[10px] font-bold text-slate-700 dark:text-slate-300">Security</span>
                        </label>
                        <label class="flex flex-col items-center justify-center p-3 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/50 dark:bg-slate-900/50 hover:bg-slate-100 dark:hover:bg-slate-800/30 cursor-pointer transition-all">
                            <input type="radio" name="role" value="admin" class="sr-only" onchange="updateFormAction(this.value)">
                            <i data-lucide="user-cog" class="w-5 h-5 text-violet-500 mb-1"></i>
                            <span class="text-[10px] font-bold text-slate-700 dark:text-slate-300">Admin</span>
                        </label>
                    </div>
                </div>

                <div>
                    <label for="email" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Email Address</label>
                    <div class="mt-1.5 relative">
                        <input id="email" name="email" type="email" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="username@campus.edu">
                        <i data-lucide="mail" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>

                <div>
                    <div class="flex justify-between items-center">
                        <label for="password" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Password</label>
                        <a href="/auth/forgot-password/" class="text-xs text-blue-500 hover:underline">Forgot password?</a>
                    </div>
                    <div class="mt-1.5 relative">
                        <input id="password" name="password" type="password" required class="w-full px-4 py-3 pl-11 pr-10 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="••••••••">
                        <i data-lucide="lock" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                        <button type="button" onclick="togglePasswordVisibility()" class="absolute right-3.5 top-3.5 text-slate-400 hover:text-slate-600 dark:hover:text-white">
                            <i data-lucide="eye" id="password-eye-icon" class="w-4 h-4"></i>
                        </button>
                    </div>
                </div>
            </div>

            <div class="flex items-center">
                <input id="remember-me" name="remember-me" type="checkbox" class="h-4 w-4 text-blue-600 focus:ring-blue-500 border-slate-300 dark:border-slate-700 rounded bg-transparent">
                <label for="remember-me" class="ml-2 block text-xs text-slate-500 dark:text-slate-400 font-medium">
                    Keep me logged in for 30 days
                </label>
            </div>

            <div>
                <button type="submit" class="w-full flex justify-center py-3.5 px-4 border border-transparent rounded-xl text-sm font-bold text-white bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 shadow-lg shadow-blue-500/20 hover:shadow-blue-500/35 transition-all">
                    Sign In to Portal
                </button>
            </div>
        </form>
    </div>
</div>

<script>
    function updateFormAction(role) {
        const form = document.getElementById('login-form');
        if (role === 'student') {
            form.action = '/student/dashboard/';
        } else if (role === 'security') {
            form.action = '/security/dashboard/';
        } else if (role === 'admin') {
            form.action = '/admin-panel/dashboard/';
        }
        showToast(`Switched to ${role.toUpperCase()} login flow.`, 'info');
    }

    function togglePasswordVisibility() {
        const passwordInput = document.getElementById('password');
        const eyeIcon = document.getElementById('password-eye-icon');
        if (passwordInput.type === 'password') {
            passwordInput.type = 'text';
            eyeIcon.setAttribute('data-lucide', 'eye-off');
        } else {
            passwordInput.type = 'password';
            eyeIcon.setAttribute('data-lucide', 'eye');
        }
        lucide.createIcons();
    }
</script>
{% endblock %}
"""

# Write login.html
with open('templates/authentication/login.html', 'w', encoding='utf-8') as f:
    f.write(login_html)

# ----------------- AUTHENTICATION: REGISTER -----------------
register_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Register{% endblock %}
{% block content %}
<div class="min-h-[80vh] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 glass p-8 rounded-3xl shadow-2xl border border-white/20 dark:border-slate-800/80 relative overflow-hidden">
        
        <div class="absolute -top-12 -left-12 w-24 h-24 bg-blue-500/10 rounded-full blur-xl"></div>
        <div class="absolute -bottom-12 -right-12 w-24 h-24 bg-indigo-500/10 rounded-full blur-xl"></div>

        <div class="text-center">
            <div class="mx-auto h-12 w-12 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <i data-lucide="shield" class="w-6 h-6 text-white"></i>
            </div>
            <h2 class="mt-6 text-3xl font-extrabold text-slate-900 dark:text-white">Create your Account</h2>
            <p class="mt-2 text-sm text-slate-500 dark:text-slate-400">
                Already registered? <a href="/auth/login/" class="font-bold text-blue-500 hover:text-blue-400">Log in here</a>
            </p>
        </div>

        <form class="mt-8 space-y-6" action="/auth/otp/" method="GET">
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-2">Account Type</label>
                    <div class="grid grid-cols-2 gap-2">
                        <label class="flex items-center gap-2 p-3 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/50 dark:bg-slate-900/50 hover:bg-slate-100 dark:hover:bg-slate-800/30 cursor-pointer transition-all">
                            <input type="radio" name="role" value="student" checked class="text-blue-600">
                            <span class="text-xs font-bold text-slate-700 dark:text-slate-300">Student / Parent</span>
                        </label>
                        <label class="flex items-center gap-2 p-3 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/50 dark:bg-slate-900/50 hover:bg-slate-100 dark:hover:bg-slate-800/30 cursor-pointer transition-all">
                            <input type="radio" name="role" value="security" class="text-indigo-600">
                            <span class="text-xs font-bold text-slate-700 dark:text-slate-300">Security Staff</span>
                        </label>
                    </div>
                </div>

                <div>
                    <label for="name" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Full Name</label>
                    <div class="mt-1.5 relative">
                        <input id="name" name="name" type="text" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="John Doe">
                        <i data-lucide="user" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>

                <div>
                    <label for="email" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Campus Email</label>
                    <div class="mt-1.5 relative">
                        <input id="email" name="email" type="email" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="john.doe@campus.edu">
                        <i data-lucide="mail" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>

                <div>
                    <label for="password" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Password</label>
                    <div class="mt-1.5 relative">
                        <input id="password" name="password" type="password" required class="w-full px-4 py-3 pl-11 pr-10 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="••••••••">
                        <i data-lucide="lock" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>
            </div>

            <div class="flex items-start">
                <input id="terms" name="terms" type="checkbox" required class="h-4 w-4 text-blue-600 focus:ring-blue-500 border-slate-300 dark:border-slate-700 rounded bg-transparent mt-0.5">
                <label for="terms" class="ml-2 block text-xs text-slate-500 dark:text-slate-400 font-medium">
                    I agree to the <a href="#" class="text-blue-500 hover:underline">Safety Policy & Terms of Service</a>.
                </label>
            </div>

            <div>
                <button type="submit" class="w-full flex justify-center py-3.5 px-4 border border-transparent rounded-xl text-sm font-bold text-white bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 shadow-lg shadow-blue-500/20 hover:shadow-blue-500/35 transition-all">
                    Register Account
                </button>
            </div>
        </form>
    </div>
</div>
{% endblock %}
"""

# Write register.html
with open('templates/authentication/register.html', 'w', encoding='utf-8') as f:
    f.write(register_html)

# ----------------- AUTHENTICATION: FORGOT PASSWORD -----------------
forgot_password_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Forgot Password{% endblock %}
{% block content %}
<div class="min-h-[80vh] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 glass p-8 rounded-3xl shadow-2xl border border-white/20 dark:border-slate-800/80 relative overflow-hidden">
        
        <div class="absolute -top-12 -left-12 w-24 h-24 bg-blue-500/10 rounded-full blur-xl"></div>
        <div class="absolute -bottom-12 -right-12 w-24 h-24 bg-indigo-500/10 rounded-full blur-xl"></div>

        <div class="text-center">
            <div class="mx-auto h-12 w-12 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <i data-lucide="key" class="w-6 h-6 text-white"></i>
            </div>
            <h2 class="mt-6 text-3xl font-extrabold text-slate-900 dark:text-white">Recover Password</h2>
            <p class="mt-2 text-sm text-slate-500 dark:text-slate-400">
                Enter your campus email and we will send you an OTP to reset your password.
            </p>
        </div>

        <form class="mt-8 space-y-6" action="/auth/otp/" method="GET">
            <div class="space-y-4">
                <div>
                    <label for="email" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Campus Email Address</label>
                    <div class="mt-1.5 relative">
                        <input id="email" name="email" type="email" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="john.doe@campus.edu">
                        <i data-lucide="mail" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>
            </div>

            <div class="flex items-center justify-between">
                <a href="/auth/login/" class="text-xs text-slate-500 dark:text-slate-400 hover:underline flex items-center gap-1">
                    <i data-lucide="arrow-left" class="w-3.5 h-3.5"></i> Back to Login
                </a>
            </div>

            <div>
                <button type="submit" class="w-full flex justify-center py-3.5 px-4 border border-transparent rounded-xl text-sm font-bold text-white bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 shadow-lg shadow-blue-500/20 hover:shadow-blue-500/35 transition-all">
                    Send Verification Code
                </button>
            </div>
        </form>
    </div>
</div>
{% endblock %}
"""

# Write forgot_password.html
with open('templates/authentication/forgot_password.html', 'w', encoding='utf-8') as f:
    f.write(forgot_password_html)

# ----------------- AUTHENTICATION: OTP VERIFICATION -----------------
otp_verification_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | OTP Verification{% endblock %}
{% block content %}
<div class="min-h-[80vh] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 glass p-8 rounded-3xl shadow-2xl border border-white/20 dark:border-slate-800/80 relative overflow-hidden">
        
        <div class="absolute -top-12 -left-12 w-24 h-24 bg-blue-500/10 rounded-full blur-xl"></div>
        <div class="absolute -bottom-12 -right-12 w-24 h-24 bg-indigo-500/10 rounded-full blur-xl"></div>

        <div class="text-center">
            <div class="mx-auto h-12 w-12 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <i data-lucide="check-square" class="w-6 h-6 text-white"></i>
            </div>
            <h2 class="mt-6 text-3xl font-extrabold text-slate-900 dark:text-white">Verify OTP</h2>
            <p class="mt-2 text-sm text-slate-500 dark:text-slate-400">
                We've sent a 6-digit confirmation code to your email.
            </p>
        </div>

        <form class="mt-8 space-y-6" action="/auth/reset-password/" method="GET">
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400 text-center mb-3">Verification Code</label>
                    <div class="flex justify-between gap-2 max-w-xs mx-auto">
                        <input type="text" maxlength="1" required class="otp-input w-12 h-12 text-center text-xl font-bold rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all">
                        <input type="text" maxlength="1" required class="otp-input w-12 h-12 text-center text-xl font-bold rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all">
                        <input type="text" maxlength="1" required class="otp-input w-12 h-12 text-center text-xl font-bold rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all">
                        <input type="text" maxlength="1" required class="otp-input w-12 h-12 text-center text-xl font-bold rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all">
                        <input type="text" maxlength="1" required class="otp-input w-12 h-12 text-center text-xl font-bold rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all">
                        <input type="text" maxlength="1" required class="otp-input w-12 h-12 text-center text-xl font-bold rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all">
                    </div>
                </div>
            </div>

            <div class="text-center">
                <p class="text-xs text-slate-500 dark:text-slate-400">
                    Didn't receive code? <button type="button" onclick="resendOtp()" class="font-bold text-blue-500 hover:text-blue-400">Resend Code</button>
                </p>
            </div>

            <div>
                <button type="submit" class="w-full flex justify-center py-3.5 px-4 border border-transparent rounded-xl text-sm font-bold text-white bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 shadow-lg shadow-blue-500/20 hover:shadow-blue-500/35 transition-all">
                    Verify Code & Proceed
                </button>
            </div>
        </form>
    </div>
</div>

<script>
    // Autofocus next input
    document.addEventListener("DOMContentLoaded", () => {
        const inputs = document.querySelectorAll('.otp-input');
        inputs.forEach((input, index) => {
            input.addEventListener('keyup', (e) => {
                if (e.target.value.length === 1 && index < inputs.length - 1) {
                    inputs[index + 1].focus();
                }
                if (e.key === 'Backspace' && index > 0) {
                    inputs[index - 1].focus();
                }
            });
        });
    });

    function resendOtp() {
        showToast("A new verification code has been sent.", "success");
    }
</script>
{% endblock %}
"""

# Write otp_verification.html
with open('templates/authentication/otp_verification.html', 'w', encoding='utf-8') as f:
    f.write(otp_verification_html)

# ----------------- AUTHENTICATION: RESET PASSWORD -----------------
reset_password_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Reset Password{% endblock %}
{% block content %}
<div class="min-h-[80vh] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8 glass p-8 rounded-3xl shadow-2xl border border-white/20 dark:border-slate-800/80 relative overflow-hidden">
        
        <div class="absolute -top-12 -left-12 w-24 h-24 bg-blue-500/10 rounded-full blur-xl"></div>
        <div class="absolute -bottom-12 -right-12 w-24 h-24 bg-indigo-500/10 rounded-full blur-xl"></div>

        <div class="text-center">
            <div class="mx-auto h-12 w-12 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <i data-lucide="shield-alert" class="w-6 h-6 text-white"></i>
            </div>
            <h2 class="mt-6 text-3xl font-extrabold text-slate-900 dark:text-white">Reset Password</h2>
            <p class="mt-2 text-sm text-slate-500 dark:text-slate-400">
                Please type your new strong password below.
            </p>
        </div>

        <form class="mt-8 space-y-6" action="/auth/login/" method="GET" id="reset-pass-form">
            <div class="space-y-4">
                <div>
                    <label for="new_password" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">New Password</label>
                    <div class="mt-1.5 relative">
                        <input id="new_password" name="new_password" type="password" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="••••••••">
                        <i data-lucide="lock" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>

                <div>
                    <label for="confirm_password" class="block text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Confirm Password</label>
                    <div class="mt-1.5 relative">
                        <input id="confirm_password" name="confirm_password" type="password" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/50 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="••••••••">
                        <i data-lucide="lock-keyhole" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                    </div>
                </div>
            </div>

            <div>
                <button type="submit" onclick="confirmReset(event)" class="w-full flex justify-center py-3.5 px-4 border border-transparent rounded-xl text-sm font-bold text-white bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 shadow-lg shadow-blue-500/20 hover:shadow-blue-500/35 transition-all">
                    Update Password
                </button>
            </div>
        </form>
    </div>
</div>

<script>
    function confirmReset(e) {
        e.preventDefault();
        const p1 = document.getElementById('new_password').value;
        const p2 = document.getElementById('confirm_password').value;
        if(p1 !== p2) {
            showToast("Passwords do not match!", "danger");
            return;
        }
        showToast("Password reset successfully! Redirecting to login...", "success");
        setTimeout(() => {
            document.getElementById('reset-pass-form').submit();
        }, 1500);
    }
</script>
{% endblock %}
"""

# Write reset_password.html
with open('templates/authentication/reset_password.html', 'w', encoding='utf-8') as f:
    f.write(reset_password_html)

print("Authentication pages created.")
