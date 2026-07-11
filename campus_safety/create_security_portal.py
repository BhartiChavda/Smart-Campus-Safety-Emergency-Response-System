import os

os.makedirs('templates/security', exist_ok=True)

# ----------------- SECURITY: DASHBOARD -----------------
dashboard_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Dashboard{% endblock %}
{% block extra_head %}
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
{% endblock %}
{% block content %}
<div class="space-y-6">
    <!-- Live Dispatch Banner -->
    <div class="glass p-6 rounded-3xl border border-red-500/20 bg-gradient-to-r from-red-500/5 to-transparent flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
            <div class="flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-red-500 animate-ping"></span>
                <span class="w-3 h-3 rounded-full bg-red-500"></span>
                <h2 class="font-extrabold text-lg text-red-500">ACTIVE EMERGENCY RADAR</h2>
            </div>
            <p class="text-xs text-slate-400 mt-1">Real-time alert coordination. Incoming SOS requests will stream below.</p>
        </div>
        <div class="flex gap-2">
            <span class="px-3.5 py-1.5 bg-slate-100 dark:bg-slate-800 rounded-xl text-xs font-bold text-slate-600 dark:text-slate-300">Duty Shift: Night (8 PM - 8 AM)</span>
            <span class="px-3.5 py-1.5 bg-emerald-500/10 border border-emerald-500/20 text-emerald-500 rounded-xl text-xs font-bold">Status: Online & Ready</span>
        </div>
    </div>

    <!-- Stats summary row -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-red-500/10 text-red-500 flex items-center justify-center">
                <i data-lucide="alert-octagon" class="w-6 h-6 animate-pulse"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Active SOS Alarms</p>
                <p class="text-xl font-bold text-red-500">1 Alarm Active</p>
            </div>
        </div>
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-amber-500/10 text-amber-500 flex items-center justify-center">
                <i data-lucide="megaphone" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Pending Reports</p>
                <p class="text-xl font-bold text-slate-800 dark:text-white">3 Incidents</p>
            </div>
        </div>
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-blue-500/10 text-blue-500 flex items-center justify-center">
                <i data-lucide="users" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Students Tracked</p>
                <p class="text-xl font-bold text-slate-800 dark:text-white">124 Online</p>
            </div>
        </div>
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-emerald-500/10 text-emerald-500 flex items-center justify-center">
                <i data-lucide="clock" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Avg Response Time</p>
                <p class="text-xl font-bold text-slate-800 dark:text-white">4.2 Minutes</p>
            </div>
        </div>
    </div>

    <!-- Heatmap & SOS Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Live Emergency Request Dispatch Card -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4 flex flex-col justify-between">
            <div>
                <h3 class="font-bold text-lg text-slate-800 dark:text-white flex items-center gap-2 mb-4">
                    <i data-lucide="radio" class="text-red-500 w-5 h-5 animate-ping"></i> Live Emergency Requests
                </h3>
                
                <div class="space-y-4" id="emergency-requests-container">
                    <!-- SOS Request 1 -->
                    <div class="p-4 bg-red-500/5 border border-red-500/20 rounded-2xl space-y-3" id="sos-card-1">
                        <div class="flex justify-between items-start">
                            <div>
                                <h4 class="font-extrabold text-sm text-red-500">MEDICAL SOS</h4>
                                <p class="text-xs font-bold text-slate-700 dark:text-slate-300">John Doe (Student)</p>
                            </div>
                            <span class="px-2 py-0.5 bg-red-500/20 border border-red-500/30 text-red-500 font-mono text-[10px] rounded font-bold">120m away</span>
                        </div>
                        <div class="text-[11px] text-slate-500 dark:text-slate-400 space-y-1">
                            <p><strong>Location:</strong> Science Block, Corridor C</p>
                            <p><strong>Med Info:</strong> Asthmatic | Peanut Allergy</p>
                            <p><strong>Triggered:</strong> 2 mins ago</p>
                        </div>
                        <div class="flex gap-2 pt-1">
                            <button onclick="rejectCase('sos-card-1')" class="flex-1 py-2 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-xl text-xs font-bold transition-all border border-slate-200/50 dark:border-slate-800/50">Reject</button>
                            <button onclick="acceptCase('sos-card-1')" class="flex-1 py-2 bg-gradient-to-r from-red-600 to-rose-600 hover:from-red-500 hover:to-rose-500 text-white rounded-xl text-xs font-bold transition-all shadow-md shadow-red-500/25">Accept & GPS</button>
                        </div>
                    </div>
                </div>
            </div>

            <a href="/security/requests/" class="text-xs text-blue-500 hover:underline text-center font-bold mt-4 block">View All SOS Requests Log</a>
        </div>

        <!-- Campus safety map and active locations -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <div class="flex justify-between items-center">
                <h3 class="font-bold text-lg flex items-center gap-2">
                    <i data-lucide="map" class="text-blue-500 w-5 h-5"></i> Campus Safety Heat Map & Patrol Grid
                </h3>
                <span class="text-xs text-emerald-500 font-semibold flex items-center gap-1"><i data-lucide="circle-dot" class="w-3.5 h-3.5"></i> Live tracking active</span>
            </div>
            <div id="security-heatmap" class="h-80 w-full rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden relative z-10"></div>
        </div>
    </div>
</div>

<script>
    document.addEventListener("DOMContentLoaded", () => {
        // Initialize interactive Leaflet map
        const map = L.map('security-heatmap').setView([23.0225, 72.5714], 16);
        
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '© OpenStreetMap'
        }).addTo(map);

        // Heatmap Circle representations (e.g. low-safety risk zone, active alarms)
        L.circle([23.0220, 72.5710], {
            color: '#ef4444',
            fillColor: '#ef4444',
            fillOpacity: 0.3,
            radius: 80
        }).addTo(map).bindPopup("<b>Active Medical emergency Area</b>");

        L.circle([23.0245, 72.5735], {
            color: '#f59e0b',
            fillColor: '#f59e0b',
            fillOpacity: 0.15,
            radius: 100
        }).addTo(map).bindPopup("<b>Minor Incident Report Zone (Parking Lot B)</b>");

        // Add Active Officers pins
        const officerIcon = L.divIcon({
            html: '<div class="w-4 h-4 bg-emerald-500 rounded-full border-2 border-white ring-4 ring-emerald-500/30"></div>',
            className: 'custom-officer',
            iconSize: [16, 16]
        });
        L.marker([23.0225, 72.5714], {icon: officerIcon}).addTo(map).bindPopup("<b>You (Officer Carter)</b>");
        L.marker([23.0235, 72.5728], {icon: officerIcon}).addTo(map).bindPopup("<b>Officer Martinez</b>");
    });

    function acceptCase(id) {
        showToast("Emergency accepted! Dispatch routing coordinates marked on GPS.", "success");
        const card = document.getElementById(id);
        card.innerHTML = `
            <div class="flex justify-between items-center text-xs">
                <span class="font-extrabold text-emerald-500 flex items-center gap-1"><i data-lucide="check" class="w-4 h-4"></i> Case In Progress</span>
                <button onclick="navigateCase()" class="px-3 py-1 bg-blue-600 hover:bg-blue-500 text-white rounded-lg font-bold">NAVIGATE</button>
            </div>
        `;
        lucide.createIcons();
    }

    function rejectCase(id) {
        document.getElementById(id).remove();
        showToast("SOS alert dismissed or rerouted.", "warning");
        const container = document.getElementById('emergency-requests-container');
        if(container.children.length === 0) {
            container.innerHTML = `
                <div class="text-center py-8 text-slate-400">
                    <i data-lucide="shield-check" class="w-10 h-10 mx-auto mb-2 opacity-30"></i>
                    <p class="text-xs font-semibold">No active SOS requests</p>
                </div>
            `;
            lucide.createIcons();
        }
    }

    function navigateCase() {
        showToast("Recalculating shortest path route to Science Block...", "info");
    }
</script>
{% endblock %}
"""

# Write dashboard.html
with open('templates/security/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(dashboard_html)

# ----------------- SECURITY: EMERGENCY REQUESTS -----------------
emergency_requests_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | SOS Requests{% endblock %}
{% block content %}
<div class="space-y-6 max-w-4xl mx-auto py-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Incoming SOS Dispatch Control</h1>
            <p class="text-xs text-slate-400">Manage, locate, and accept incoming emergency alerts raised by students.</p>
        </div>
        <i data-lucide="radio" class="w-6 h-6 text-red-500 animate-pulse"></i>
    </div>

    <div class="space-y-4" id="emergency-requests-list">
        <!-- Card 1 -->
        <div class="glass p-6 rounded-3xl border border-red-500/20 bg-gradient-to-r from-red-500/5 to-transparent flex flex-col md:flex-row justify-between gap-6" id="req-card-1">
            <div class="space-y-3 flex-1">
                <div class="flex items-center gap-2">
                    <span class="px-2.5 py-0.5 bg-red-500/10 text-red-500 border border-red-500/20 font-bold text-[9px] rounded uppercase">Medical SOS</span>
                    <span class="text-xs font-mono font-bold text-slate-400">120m away | Science Block C</span>
                </div>
                <h3 class="font-extrabold text-lg">Student: John Doe</h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Critical Medical Detail: Asthma attack. Inhaler located in student's blue backpack.</p>
                <div class="grid grid-cols-2 gap-4 text-[11px] text-slate-400">
                    <p><strong>Phone:</strong> +1 (555) 302-3920</p>
                    <p><strong>GPS coords:</strong> 23.0220 N, 72.5710 E</p>
                </div>
            </div>
            <div class="flex md:flex-col justify-end gap-2 md:w-44">
                <button onclick="actionRequest('req-card-1', 'Accepted')" class="w-full py-3 bg-red-600 hover:bg-red-500 text-white rounded-xl text-xs font-bold transition-all shadow-md shadow-red-500/20">Accept Alert</button>
                <button onclick="actionRequest('req-card-1', 'Rejected')" class="w-full py-3 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-xl text-xs font-bold transition-all">Dismiss</button>
            </div>
        </div>

        <!-- Card 2 -->
        <div class="glass p-6 rounded-3xl border border-orange-500/20 bg-gradient-to-r from-orange-500/5 to-transparent flex flex-col md:flex-row justify-between gap-6" id="req-card-2">
            <div class="space-y-3 flex-1">
                <div class="flex items-center gap-2">
                    <span class="px-2.5 py-0.5 bg-orange-500/10 text-orange-500 border border-orange-500/20 font-bold text-[9px] rounded uppercase">Security Threat</span>
                    <span class="text-xs font-mono font-bold text-slate-400">450m away | Parking Lot B</span>
                </div>
                <h3 class="font-extrabold text-lg">Student: Jane Smith</h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Suspicious individual spotted lingering around locked vehicles. Student is currently tracking inside the library vestibule.</p>
                <div class="grid grid-cols-2 gap-4 text-[11px] text-slate-400">
                    <p><strong>Phone:</strong> +1 (555) 302-4412</p>
                    <p><strong>GPS coords:</strong> 23.0245 N, 72.5735 E</p>
                </div>
            </div>
            <div class="flex md:flex-col justify-end gap-2 md:w-44">
                <button onclick="actionRequest('req-card-2', 'Accepted')" class="w-full py-3 bg-red-600 hover:bg-red-500 text-white rounded-xl text-xs font-bold transition-all shadow-md shadow-red-500/20">Accept Alert</button>
                <button onclick="actionRequest('req-card-2', 'Rejected')" class="w-full py-3 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-xl text-xs font-bold transition-all">Dismiss</button>
            </div>
        </div>
    </div>
</div>

<script>
    function actionRequest(cardId, action) {
        showToast(`SOS alert marked as: ${action}`, action === 'Accepted' ? 'success' : 'warning');
        document.getElementById(cardId).remove();
        const list = document.getElementById('emergency-requests-list');
        if(list.children.length === 0) {
            list.innerHTML = `
                <div class="text-center py-12 text-slate-400">
                    <i data-lucide="radio-off" class="w-12 h-12 mx-auto mb-3 opacity-30"></i>
                    <p class="text-sm font-medium">No pending emergency dispatches</p>
                </div>
            `;
            lucide.createIcons();
        }
    }
</script>
{% endblock %}
"""

# Write emergency_requests.html
with open('templates/security/emergency_requests.html', 'w', encoding='utf-8') as f:
    f.write(emergency_requests_html)

# ----------------- SECURITY: INCIDENT REPORTS -----------------
incident_reports_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Incident Reports{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Student Incident Reports</h1>
            <p class="text-xs text-slate-400">Review non-emergency threat reports, vandalism, theft, or hazard alerts.</p>
        </div>
        <div class="flex gap-2">
            <input type="text" id="report-search" placeholder="Search report details..." class="px-4 py-2 text-xs rounded-lg bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none">
            <select id="report-status-filter" class="px-3 py-2 text-xs rounded-lg bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none">
                <option value="all">All statuses</option>
                <option value="pending">Pending</option>
                <option value="resolved">Resolved</option>
            </select>
        </div>
    </div>

    <!-- Reports Table / Card List -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
                <thead>
                    <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase tracking-wider">
                        <th class="p-4">Category</th>
                        <th class="p-4">Description</th>
                        <th class="p-4">Location</th>
                        <th class="p-4">Severity</th>
                        <th class="p-4">Reporter</th>
                        <th class="p-4">Date</th>
                        <th class="p-4 text-right">Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 dark:divide-slate-850">
                    <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                        <td class="p-4 font-bold text-amber-500">Property Damage</td>
                        <td class="p-4 max-w-xs truncate">Broken glass panel at entrance door of Science Annex Block. Sparks exposed.</td>
                        <td class="p-4">Science Annex Door</td>
                        <td class="p-4"><span class="px-2 py-0.5 bg-amber-500/10 text-amber-500 border border-amber-500/20 rounded font-bold">MEDIUM</span></td>
                        <td class="p-4 text-slate-400 font-medium">Anonymous</td>
                        <td class="p-4 text-slate-400">Today, 9:30 AM</td>
                        <td class="p-4 text-right">
                            <button onclick="resolveReport(this)" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg font-bold">Resolve</button>
                        </td>
                    </tr>
                    <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                        <td class="p-4 font-bold text-blue-500">Theft</td>
                        <td class="p-4 max-w-xs truncate">A red mountain bicycle stolen from library racks between 2 PM and 4 PM.</td>
                        <td class="p-4">Library Bike Racks</td>
                        <td class="p-4"><span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 rounded font-bold">LOW</span></td>
                        <td class="p-4">Jane Doe (Student)</td>
                        <td class="p-4 text-slate-400">Yesterday, 4:15 PM</td>
                        <td class="p-4 text-right">
                            <button onclick="resolveReport(this)" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg font-bold">Resolve</button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>

<script>
    function resolveReport(button) {
        showToast("Incident report successfully marked as RESOLVED.", "success");
        const row = button.closest('tr');
        row.style.opacity = '0.4';
        button.disabled = true;
        button.innerText = "Resolved";
        button.className = "px-3 py-1.5 bg-slate-100 dark:bg-slate-800 text-slate-400 rounded-lg font-bold cursor-not-allowed";
    }
</script>
{% endblock %}
"""

# Write incident_reports.html
with open('templates/security/incident_reports.html', 'w', encoding='utf-8') as f:
    f.write(incident_reports_html)

print("Created security dashboard, emergency requests and incident reports.")
