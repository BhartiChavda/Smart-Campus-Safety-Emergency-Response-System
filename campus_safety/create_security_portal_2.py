import os

os.makedirs('templates/security', exist_ok=True)

# ----------------- SECURITY: LIVE TRACKING -----------------
live_tracking_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Tracking{% endblock %}
{% block extra_head %}
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Active Student GPS Radar</h1>
            <p class="text-xs text-slate-400">Continuous coordinates feed of active users and emergency dispatch routes.</p>
        </div>
        <div class="flex gap-2">
            <span class="px-3.5 py-1.5 bg-blue-500/10 border border-blue-500/20 text-blue-500 rounded-xl text-xs font-bold flex items-center gap-1.5"><i data-lucide="compass" class="w-4 h-4 animate-spin"></i> GIS Link Active</span>
        </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Live Map Grid -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <div id="tracking-map" class="h-[450px] w-full rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden relative z-10"></div>
        </div>

        <!-- Sidebar Roster Info -->
        <div class="space-y-6">
            <!-- Active Students Panel -->
            <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
                <h3 class="font-bold text-sm flex items-center gap-2">
                    <i data-lucide="users" class="text-blue-500 w-4 h-4"></i> Streaming Students (3)
                </h3>
                
                <div class="space-y-3 text-xs">
                    <div class="p-3 bg-slate-100 dark:bg-slate-900/40 rounded-xl border border-slate-200/50 dark:border-slate-800/50 flex justify-between items-center">
                        <div>
                            <p class="font-bold">John Doe</p>
                            <p class="text-[10px] text-slate-400">Science Block C</p>
                        </div>
                        <span class="px-2 py-0.5 bg-red-500/10 text-red-500 border border-red-500/20 font-bold rounded text-[9px] animate-pulse">SOS ACTIVE</span>
                    </div>
                    <div class="p-3 bg-slate-100 dark:bg-slate-900/40 rounded-xl border border-slate-200/50 dark:border-slate-800/50 flex justify-between items-center">
                        <div>
                            <p class="font-bold">Jane Smith</p>
                            <p class="text-[10px] text-slate-400">Library Racks</p>
                        </div>
                        <span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 font-bold rounded text-[9px]">SAFE PATH</span>
                    </div>
                    <div class="p-3 bg-slate-100 dark:bg-slate-900/40 rounded-xl border border-slate-200/50 dark:border-slate-800/50 flex justify-between items-center">
                        <div>
                            <p class="font-bold">Mark Henderson</p>
                            <p class="text-[10px] text-slate-400">Lincoln Dormitory</p>
                        </div>
                        <span class="px-2 py-0.5 bg-slate-100 dark:bg-slate-800 text-slate-500 font-bold rounded text-[9px]">IDLE</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

<script>
    document.addEventListener("DOMContentLoaded", () => {
        // Initialize interactive Leaflet map
        const map = L.map('tracking-map').setView([23.0225, 72.5714], 16);
        
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '© OpenStreetMap'
        }).addTo(map);

        // Add markers
        const studentIconRed = L.divIcon({
            html: '<div class="w-4 h-4 bg-red-500 rounded-full border-2 border-white ring-4 ring-red-500/30 animate-pulse"></div>',
            className: 'custom-student-red',
            iconSize: [16, 16]
        });
        const studentIconBlue = L.divIcon({
            html: '<div class="w-4 h-4 bg-blue-500 rounded-full border-2 border-white ring-4 ring-blue-500/30"></div>',
            className: 'custom-student-blue',
            iconSize: [16, 16]
        });
        
        L.marker([23.0220, 72.5710], {icon: studentIconRed}).addTo(map).bindPopup("<b>John Doe (SOS)</b>");
        L.marker([23.0232, 72.5720], {icon: studentIconBlue}).addTo(map).bindPopup("<b>Jane Smith (Safe Route)</b>");
    });
</script>
{% endblock %}
"""

# Write live_tracking.html
with open('templates/security/live_tracking.html', 'w', encoding='utf-8') as f:
    f.write(live_tracking_html)

# ----------------- SECURITY: NOTIFICATIONS -----------------
notifications_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Notifications{% endblock %}
{% block content %}
<div class="max-w-3xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Security Dispatch Alerts Log</h1>
            <p class="text-xs text-slate-400">Critical notifications and safety updates for security personnel.</p>
        </div>
        <button onclick="clearNotifications()" class="text-xs font-semibold text-blue-500 hover:underline">Clear Logs</button>
    </div>

    <div class="space-y-3" id="sec-notifications-list">
        <div class="glass p-5 rounded-2xl border border-red-500/20 bg-gradient-to-r from-red-500/5 to-transparent flex gap-4">
            <div class="w-10 h-10 rounded-xl bg-red-500/10 text-red-500 flex items-center justify-center flex-shrink-0">
                <i data-lucide="alert-octagon" class="w-5 h-5"></i>
            </div>
            <div class="flex-1">
                <div class="flex justify-between items-start">
                    <h4 class="font-bold text-sm text-red-500">SOS REQUEST TRIGGERED</h4>
                    <span class="text-[10px] text-slate-400">5 mins ago</span>
                </div>
                <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">Student Alex Carter triggered emergency SOS alert near library gate. Location dispatch active.</p>
            </div>
        </div>

        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex gap-4">
            <div class="w-10 h-10 rounded-xl bg-blue-500/10 text-blue-500 flex items-center justify-center flex-shrink-0">
                <i data-lucide="shield" class="w-5 h-5"></i>
            </div>
            <div class="flex-1">
                <div class="flex justify-between items-start">
                    <h4 class="font-bold text-sm">PATROL DISPATCH REPORT</h4>
                    <span class="text-[10px] text-slate-400">1 hour ago</span>
                </div>
                <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">Officer Martinez checked-in at Science Block checkpoint successfully.</p>
            </div>
        </div>
    </div>
</div>

<script>
    function clearNotifications() {
        document.getElementById('sec-notifications-list').innerHTML = `
            <div class="text-center py-12 text-slate-400">
                <i data-lucide="bell-off" class="w-12 h-12 mx-auto mb-3 opacity-30"></i>
                <p class="text-sm font-medium">No new security log records</p>
            </div>
        `;
        lucide.createIcons();
        showToast("Security notifications log cleared.", "info");
    }
</script>
{% endblock %}
"""

# Write notifications.html
with open('templates/security/notifications.html', 'w', encoding='utf-8') as f:
    f.write(notifications_html)

# ----------------- SECURITY: STUDENTS -----------------
students_html = """{% extends "base.html" %}
# templates/security/students.html
{% block title %}ShieldCampus | Student Directory{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Student Security Directory</h1>
            <p class="text-xs text-slate-400">Search and lookup student medical summaries and emergency contacts.</p>
        </div>
        <div>
            <input type="text" id="students-search" placeholder="Search student name or roll..." class="px-4 py-2 text-xs rounded-lg bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none">
        </div>
    </div>

    <!-- Student directory list -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
                <thead>
                    <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase tracking-wider">
                        <th class="p-4">Student</th>
                        <th class="p-4">Roll ID</th>
                        <th class="p-4">Department</th>
                        <th class="p-4">Blood Group</th>
                        <th class="p-4">Allergies / Critical Info</th>
                        <th class="p-4">Parent Phone</th>
                        <th class="p-4 text-right">Status</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 dark:divide-slate-850">
                    <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                        <td class="p-4 font-bold">Alex Carter</td>
                        <td class="p-4 font-mono">#2026CS88</td>
                        <td class="p-4">Computer Science</td>
                        <td class="p-4 font-bold text-red-500">O+</td>
                        <td class="p-4">Asthma, Penicillin allergy</td>
                        <td class="p-4 font-mono">+1 (555) 123-4567</td>
                        <td class="p-4 text-right"><span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 font-bold rounded">SAFE</span></td>
                    </tr>
                    <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                        <td class="p-4 font-bold">John Doe</td>
                        <td class="p-4 font-mono">#2026EE14</td>
                        <td class="p-4">Electrical Eng</td>
                        <td class="p-4 font-bold text-red-500">A-</td>
                        <td class="p-4">Diabetes, Peanut Allergy</td>
                        <td class="p-4 font-mono">+1 (555) 890-4412</td>
                        <td class="p-4 text-right"><span class="px-2 py-0.5 bg-red-500/10 text-red-500 border border-red-500/20 font-bold rounded animate-pulse">SOS ACTIVE</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write students.html
with open('templates/security/students.html', 'w', encoding='utf-8') as f:
    f.write(students_html)

# ----------------- SECURITY: ANALYTICS -----------------
analytics_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Analytics{% endblock %}
{% block extra_head %}
<!-- Chart.js CDN -->
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Emergency Response Analytics</h1>
            <p class="text-xs text-slate-400">View safety incident trends and patrol performance metrics.</p>
        </div>
        <i data-lucide="trending-up" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Charts Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- Chart 1: SOS triggers line -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-bold text-sm text-slate-400 uppercase tracking-wider">Weekly Incident Trends</h3>
            <div class="h-64">
                <canvas id="weekly-trends-chart"></canvas>
            </div>
        </div>

        <!-- Chart 2: response times -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-bold text-sm text-slate-400 uppercase tracking-wider">Average Response Time (Mins)</h3>
            <div class="h-64">
                <canvas id="response-time-chart"></canvas>
            </div>
        </div>
    </div>
</div>

<script>
    document.addEventListener("DOMContentLoaded", () => {
        // Line chart setup
        new Chart(document.getElementById('weekly-trends-chart').getContext('2d'), {
            type: 'line',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                datasets: [{
                    label: 'Alarms Raised',
                    data: [4, 2, 7, 3, 5, 8, 2],
                    borderColor: '#3b82f6',
                    tension: 0.4,
                    fill: false
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        });

        // Bar chart setup
        new Chart(document.getElementById('response-time-chart').getContext('2d'), {
            type: 'bar',
            data: {
                labels: ['Med Dispatch', 'Fire Dispatch', 'Bullying Alert', 'Suspicion Patrol'],
                datasets: [{
                    label: 'Minutes',
                    data: [3.2, 5.1, 4.0, 4.8],
                    backgroundColor: ['#ef4444', '#f59e0b', '#6366f1', '#3b82f6']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        });
    });
</script>
{% endblock %}
"""

# Write analytics.html
with open('templates/security/analytics.html', 'w', encoding='utf-8') as f:
    f.write(analytics_html)

# ----------------- SECURITY: PROFILE -----------------
profile_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Profile{% endblock %}
{% block content %}
<div class="max-w-4xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Security Officer Details</h1>
            <p class="text-xs text-slate-400">View rank, assigned patrol blocks, shift timelines and badges.</p>
        </div>
        <i data-lucide="shield" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <!-- Main Badge -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col items-center text-center space-y-4">
            <div class="w-24 h-24 rounded-full bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-xl">
                <i data-lucide="shield-check" class="w-12 h-12 text-white"></i>
            </div>
            <div>
                <h3 class="font-extrabold text-lg">Alex Carter</h3>
                <p class="text-xs text-blue-500 font-bold uppercase tracking-wider">Rank: Senior Dispatcher</p>
                <p class="text-xs text-slate-400 mt-1">Badge ID: #SC-9044</p>
            </div>
        </div>

        <!-- Shift & Rota -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 md:col-span-2 space-y-4">
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 border-b pb-1">Duty Roster</h3>
            
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div>
                    <span class="text-slate-400">Active Shift</span>
                    <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Night Patrol (8:00 PM - 8:00 AM)</p>
                </div>
                <div>
                    <span class="text-slate-400">Assigned Zone</span>
                    <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Zone Alpha (Science & Dorm Blocks)</p>
                </div>
                <div>
                    <span class="text-slate-400">Supervisor</span>
                    <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Captain Marcus Vance</p>
                </div>
                <div>
                    <span class="text-slate-400">Radio Channel</span>
                    <p class="font-mono font-bold text-slate-800 dark:text-slate-200 mt-0.5">VHF CH-14 (156.700 MHz)</p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write profile.html
with open('templates/security/profile.html', 'w', encoding='utf-8') as f:
    f.write(profile_html)

# ----------------- SECURITY: SETTINGS -----------------
settings_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Settings{% endblock %}
{% block content %}
<div class="max-w-3xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Security Portal Settings</h1>
            <p class="text-xs text-slate-400">Configure radio dispatcher preferences, auto alerts, and sync locks.</p>
        </div>
        <i data-lucide="settings" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="glass rounded-3xl p-6 border border-white/20 dark:border-slate-800/80 space-y-6">
        <div>
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-4">Dispatcher Preferences</h3>
            <div class="space-y-4 text-xs">
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Audio Alarm Sirens on Screen</p>
                        <p class="text-slate-400">Play alarm sound when a new SOS alert is detected.</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-500">
                </div>
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Auto-Assign Nearby Backup</p>
                        <p class="text-slate-400">Alert supporting units when responding to high-severity reports.</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-500">
                </div>
            </div>
        </div>

        <hr class="border-slate-200 dark:border-slate-800">

        <button onclick="saveSecuritySettings()" class="w-full py-3 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-xl text-xs uppercase tracking-wider shadow-lg shadow-blue-500/20">
            Save Preferences
        </button>
    </div>
</div>

<script>
    function saveSecuritySettings() {
        showToast("Security dispatcher configurations saved successfully.", "success");
    }
</script>
{% endblock %}
"""

# Write settings.html
with open('templates/security/settings.html', 'w', encoding='utf-8') as f:
    f.write(settings_html)

print("Remaining security templates generated successfully.")
