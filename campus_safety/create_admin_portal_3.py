import os

os.makedirs('templates/admin_panel', exist_ok=True)

# ----------------- ADMIN: REPORTS -----------------
reports_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Export Reports{% endblock %}
{% block content %}
<div class="max-w-3xl mx-auto py-6 space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Export Audit Logs</h1>
            <p class="text-xs text-slate-400">Download administrative logs, student medical indexes, or emergency dispatches.</p>
        </div>
        <i data-lucide="download" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Report 1 -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-extrabold text-lg flex items-center gap-2"><i data-lucide="file-text" class="text-blue-500"></i> SOS Dispatch History</h3>
            <p class="text-xs text-slate-500 dark:text-slate-400">Contains logs of student names, rolls, responder tracking paths, alarm triggers, and resolution dispatches.</p>
            <div class="flex gap-2">
                <button onclick="downloadReport('SOS-History', 'PDF')" class="flex-1 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold transition-all">Download PDF</button>
                <button onclick="downloadReport('SOS-History', 'Excel')" class="flex-1 py-2.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-xl text-xs font-bold transition-all border border-slate-200/50 dark:border-slate-800/50">Excel Log</button>
            </div>
        </div>

        <!-- Report 2 -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-extrabold text-lg flex items-center gap-2"><i data-lucide="shield-alert" class="text-indigo-500"></i> Incident Audit Roster</h3>
            <p class="text-xs text-slate-500 dark:text-slate-400">Archives non-emergency issues: damage logs, suspect descriptions, maintenance checklists, and severity scores.</p>
            <div class="flex gap-2">
                <button onclick="downloadReport('Incident-Audit', 'PDF')" class="flex-1 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold transition-all">Download PDF</button>
                <button onclick="downloadReport('Incident-Audit', 'Excel')" class="flex-1 py-2.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-xl text-xs font-bold transition-all border border-slate-200/50 dark:border-slate-800/50">Excel Log</button>
            </div>
        </div>
    </div>
</div>

<script>
    function downloadReport(name, type) {
        showToast(`Generating ${type} report for: ${name}...`, "info");
        setTimeout(() => {
            showToast(`${type} file download started.`, "success");
        }, 1500);
    }
</script>
{% endblock %}
"""

# Write reports.html
with open('templates/admin_panel/reports.html', 'w', encoding='utf-8') as f:
    f.write(reports_html)

# ----------------- ADMIN: ANALYTICS -----------------
analytics_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | System Analytics{% endblock %}
{% block extra_head %}
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Campus Safety & Analytics</h1>
            <p class="text-xs text-slate-400">Holistic statistics of all security dispatches, fire drills, and risk trends.</p>
        </div>
        <i data-lucide="pie-chart" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Charts Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- Monthly reports count -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-bold text-sm text-slate-400 uppercase tracking-wider">Incident Categories Distribution</h3>
            <div class="h-64">
                <canvas id="incident-categories-pie"></canvas>
            </div>
        </div>

        <!-- Weekly patrol activity -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-bold text-sm text-slate-400 uppercase tracking-wider">Active Alarms and Dispatches</h3>
            <div class="h-64">
                <canvas id="monthly-dispatches-bar"></canvas>
            </div>
        </div>
    </div>
</div>

<script>
    document.addEventListener("DOMContentLoaded", () => {
        // Pie Chart setup
        new Chart(document.getElementById('incident-categories-pie').getContext('2d'), {
            type: 'pie',
            data: {
                labels: ['Medical Hazard', 'Property Damage', 'Theft', 'Suspicious Activity'],
                datasets: [{
                    data: [15, 30, 25, 30],
                    backgroundColor: ['#ef4444', '#f59e0b', '#3b82f6', '#6366f1']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        });

        // Bar Chart setup
        new Chart(document.getElementById('monthly-dispatches-bar').getContext('2d'), {
            type: 'bar',
            data: {
                labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
                datasets: [{
                    label: 'Emergency Count',
                    data: [12, 19, 8, 15],
                    backgroundColor: '#6366f1'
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
with open('templates/admin_panel/analytics.html', 'w', encoding='utf-8') as f:
    f.write(analytics_html)

# ----------------- ADMIN: PROFILE -----------------
profile_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Admin Profile{% endblock %}
{% block content %}
<div class="max-w-4xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Admin Profile details</h1>
            <p class="text-xs text-slate-400">Verify system administrator permissions and configuration tokens.</p>
        </div>
        <i data-lucide="user-cog" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <!-- Main profile -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col items-center text-center space-y-4">
            <div class="w-24 h-24 rounded-full bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center shadow-xl">
                <i data-lucide="shield-check" class="w-12 h-12 text-white"></i>
            </div>
            <div>
                <h3 class="font-extrabold text-lg">Alex Carter</h3>
                <p class="text-xs text-blue-500 font-bold uppercase tracking-wider">Super Administrator</p>
                <p class="text-xs text-slate-400 mt-1">Admin Level 1</p>
            </div>
        </div>

        <!-- Details -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 md:col-span-2 space-y-4">
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 border-b pb-1">Access Authority Details</h3>
            
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div>
                    <span class="text-slate-400">Assigned Campus</span>
                    <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Central Campus Complex</p>
                </div>
                <div>
                    <span class="text-slate-400">API Access Token</span>
                    <p class="font-mono text-slate-500 mt-0.5">•••••-90244-ADMIN-LOCK</p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write profile.html
with open('templates/admin_panel/profile.html', 'w', encoding='utf-8') as f:
    f.write(profile_html)

# ----------------- ADMIN: SETTINGS -----------------
settings_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Settings{% endblock %}
{% block content %}
<div class="max-w-3xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Admin System Settings</h1>
            <p class="text-xs text-slate-400">Configure global API dispatches, SQLite syncing, SMS gateways and mapping tiles.</p>
        </div>
        <i data-lucide="settings" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="glass rounded-3xl p-6 border border-white/20 dark:border-slate-800/80 space-y-6">
        <div>
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-4">System Parameters</h3>
            <div class="space-y-4 text-xs">
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Twilio SMS Gateway Dispatch</p>
                        <p class="text-slate-400">Directly route broadcast dispatches through Twilio endpoint.</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-500">
                </div>
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Continuous GIS Syncing</p>
                        <p class="text-slate-400">Map synchronization intervals (Target standard: 5s).</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-500">
                </div>
            </div>
        </div>

        <hr class="border-slate-200 dark:border-slate-800">

        <button onclick="saveAdminSettings()" class="w-full py-3 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-xl text-xs uppercase tracking-wider shadow-lg shadow-blue-500/20">
            Save System Settings
        </button>
    </div>
</div>

<script>
    function saveAdminSettings() {
        showToast("System configurations saved successfully.", "success");
    }
</script>
{% endblock %}
"""

# Write settings.html
with open('templates/admin_panel/settings.html', 'w', encoding='utf-8') as f:
    f.write(settings_html)

print("Remaining admin portal batch 3 generated successfully.")
