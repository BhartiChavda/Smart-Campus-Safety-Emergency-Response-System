import os

os.makedirs('templates/admin_panel', exist_ok=True)

# ----------------- ADMIN: SECURITY STAFF -----------------
security_staff_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Security Staff{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Active Patrol Staff Directory</h1>
            <p class="text-xs text-slate-400">Manage security officers ranks, shifts, and check-in status logs.</p>
        </div>
        <i data-lucide="shield" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Security Staff Table -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <table class="w-full text-left text-xs border-collapse">
            <thead>
                <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase">
                    <th class="p-4">Officer Name</th>
                    <th class="p-4">Badge ID</th>
                    <th class="p-4">Zone Coverage</th>
                    <th class="p-4">Current Shift</th>
                    <th class="p-4">Radio Channel</th>
                    <th class="p-4 text-right">Status</th>
                </tr>
            </thead>
            <tbody>
                <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                    <td class="p-4 font-bold">Marcus Vance</td>
                    <td class="p-4 font-mono">#SC-9044</td>
                    <td class="p-4">Zone Alpha (Science Dept)</td>
                    <td class="p-4">Night Shift (8 PM - 8 AM)</td>
                    <td class="p-4 font-mono">CH-14 (156.7 MHz)</td>
                    <td class="p-4 text-right"><span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 font-bold rounded">ACTIVE</span></td>
                </tr>
                <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                    <td class="p-4 font-bold">Officer Martinez</td>
                    <td class="p-4 font-mono">#SC-8812</td>
                    <td class="p-4">Zone Beta (Dormitories)</td>
                    <td class="p-4">Night Shift (8 PM - 8 AM)</td>
                    <td class="p-4 font-mono">CH-14 (156.7 MHz)</td>
                    <td class="p-4 text-right"><span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 font-bold rounded">ACTIVE</span></td>
                </tr>
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
"""

# Write security_staff.html
with open('templates/admin_panel/security_staff.html', 'w', encoding='utf-8') as f:
    f.write(security_staff_html)

# ----------------- ADMIN: INCIDENTS -----------------
incidents_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Incidents Log{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Incidents Log Archive</h1>
            <p class="text-xs text-slate-400">Total record histories of student filed safety threats, maintenance hazards, and resolved issues.</p>
        </div>
        <i data-lucide="archive" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Incidents Table -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <table class="w-full text-left text-xs border-collapse">
            <thead>
                <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase">
                    <th class="p-4">Category</th>
                    <th class="p-4">Description</th>
                    <th class="p-4">Location</th>
                    <th class="p-4">Severity</th>
                    <th class="p-4">Reporter Type</th>
                    <th class="p-4 text-right">Status</th>
                </tr>
            </thead>
            <tbody>
                <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                    <td class="p-4 font-bold text-amber-500">Property Damage</td>
                    <td class="p-4 max-w-xs truncate">Broken glass panel at entrance door of Science Annex Block.</td>
                    <td class="p-4">Science Annex Door</td>
                    <td class="p-4"><span class="px-2 py-0.5 bg-amber-500/10 text-amber-500 border border-amber-500/20 rounded font-bold">MEDIUM</span></td>
                    <td class="p-4 text-slate-400">Anonymous</td>
                    <td class="p-4 text-right"><span class="px-2 py-0.5 bg-red-500/10 text-red-500 border border-red-500/20 font-bold rounded animate-pulse">PENDING</span></td>
                </tr>
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
"""

# Write incidents.html
with open('templates/admin_panel/incidents.html', 'w', encoding='utf-8') as f:
    f.write(incidents_html)

# ----------------- ADMIN: EMERGENCY ALERTS -----------------
emergency_alerts_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Emergency Alerts{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Active SOS & Broadcast History</h1>
            <p class="text-xs text-slate-400">Historical records of all SOS alerts dispatches triggered on campus.</p>
        </div>
        <i data-lucide="radio" class="w-6 h-6 text-red-500 animate-pulse"></i>
    </div>

    <!-- SOS Table -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <table class="w-full text-left text-xs border-collapse">
            <thead>
                <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase">
                    <th class="p-4">Student Reporter</th>
                    <th class="p-4">Type</th>
                    <th class="p-4">Location</th>
                    <th class="p-4">Assigned Responders</th>
                    <th class="p-4">Trigger Time</th>
                    <th class="p-4 text-right">Status</th>
                </tr>
            </thead>
            <tbody>
                <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                    <td class="p-4 font-bold">John Doe (#2026EE14)</td>
                    <td class="p-4 text-red-500 font-bold">Medical Alert</td>
                    <td class="p-4 font-mono">Science Block C</td>
                    <td class="p-4 text-slate-400">Officer Martinez, Officer Vance</td>
                    <td class="p-4 text-slate-400">Today, 2 mins ago</td>
                    <td class="p-4 text-right"><span class="px-2 py-0.5 bg-red-500/10 text-red-500 border border-red-500/20 font-bold rounded animate-pulse">ACTIVE DISPATCH</span></td>
                </tr>
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
"""

# Write emergency_alerts.html
with open('templates/admin_panel/emergency_alerts.html', 'w', encoding='utf-8') as f:
    f.write(emergency_alerts_html)

# ----------------- ADMIN: CAREERS -----------------
careers_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Careers Admin{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Careers Portal Manager</h1>
            <p class="text-xs text-slate-400">Publish, delete, or modify student job placements and internships.</p>
        </div>
        <button onclick="showToast('Creating career posting...', 'info')" class="px-4 py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold flex items-center gap-1.5 shadow-lg shadow-blue-500/15">
            <i data-lucide="plus" class="w-4 h-4"></i> Add Career Post
        </button>
    </div>

    <!-- Career List -->
    <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
        <div class="p-4 bg-slate-100/50 dark:bg-slate-900/40 border border-slate-200/50 dark:border-slate-800/50 rounded-2xl flex justify-between items-center text-xs">
            <div>
                <h4 class="font-bold text-sm">Library Assistant Coordinator</h4>
                <p class="text-slate-400 mt-0.5">Campus Work-Study | $18.00/hr</p>
            </div>
            <div class="flex gap-2">
                <button onclick="showToast('Edit posting...', 'info')" class="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 text-slate-700 dark:text-slate-300 rounded-lg">Edit</button>
                <button onclick="showToast('Post archived.', 'danger')" class="px-3 py-1.5 bg-red-500/10 hover:bg-red-500/20 text-red-500 rounded-lg">Archive</button>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write careers.html
with open('templates/admin_panel/careers.html', 'w', encoding='utf-8') as f:
    f.write(careers_html)

# ----------------- ADMIN: SCHOLARSHIPS -----------------
scholarships_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Scholarships Admin{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Scholarships Grants Manager</h1>
            <p class="text-xs text-slate-400">Administer financial merit fellowships, student aid, and safety awards.</p>
        </div>
        <button onclick="showToast('Adding scholarship...', 'info')" class="px-4 py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold flex items-center gap-1.5 shadow-lg shadow-blue-500/15">
            <i data-lucide="plus" class="w-4 h-4"></i> Add Scholarship
        </button>
    </div>

    <!-- Scholarship List -->
    <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
        <div class="p-4 bg-slate-100/50 dark:bg-slate-900/40 border border-slate-200/50 dark:border-slate-800/50 rounded-2xl flex justify-between items-center text-xs">
            <div>
                <h4 class="font-bold text-sm">Dean's Technology Excellence Award</h4>
                <p class="text-slate-400 mt-0.5">Academic Merit fellowship | $5,000 per Semester</p>
            </div>
            <div class="flex gap-2">
                <button onclick="showToast('Edit grant details...', 'info')" class="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 text-slate-700 dark:text-slate-300 rounded-lg">Edit</button>
                <button onclick="showToast('Grant removed.', 'danger')" class="px-3 py-1.5 bg-red-500/10 hover:bg-red-500/20 text-red-500 rounded-lg">Remove</button>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write scholarships.html
with open('templates/admin_panel/scholarships.html', 'w', encoding='utf-8') as f:
    f.write(scholarships_html)

print("Remaining admin portal batch 2 generated successfully.")
