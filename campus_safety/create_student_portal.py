import os

# Ensure student directory exists
os.makedirs('templates/student', exist_ok=True)

# ----------------- STUDENT: DASHBOARD -----------------
dashboard_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Student Dashboard{% endblock %}
{% block extra_head %}
<!-- Leaflet.js CDN for interactive map -->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
{% endblock %}
{% block content %}
<div class="space-y-6">
    <!-- Top Welcome Banner -->
    <div class="relative glass rounded-3xl p-6 md:p-8 overflow-hidden shadow-xl border border-white/20 dark:border-slate-800/80">
        <div class="absolute right-0 top-0 w-64 h-full bg-gradient-to-l from-blue-500/10 to-transparent pointer-events-none"></div>
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
            <div>
                <h1 class="text-2xl md:text-3xl font-extrabold tracking-tight">Welcome back, Alex!</h1>
                <p class="text-sm text-slate-500 dark:text-slate-400 mt-1">Campus Safety Status: <span class="text-emerald-500 font-bold">Secure</span>. Have a safe day at university.</p>
            </div>
            <div>
                <a href="/student/sos/" class="flex items-center justify-center gap-2 px-6 py-4 bg-red-600 hover:bg-red-500 text-white rounded-2xl font-black text-sm uppercase tracking-wider shadow-lg shadow-red-500/35 transition-all pulse-danger">
                    <i data-lucide="alert-octagon" class="w-5 h-5"></i> TRIGGER SOS ALERT
                </a>
            </div>
        </div>
    </div>

    <!-- Quick Stats Grid -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <!-- Safe Zone Status -->
        <div class="glass p-5 rounded-2xl flex items-center gap-4 border border-white/20 dark:border-slate-800/80">
            <div class="w-12 h-12 rounded-xl bg-emerald-500/10 dark:bg-emerald-500/20 text-emerald-500 flex items-center justify-center">
                <i data-lucide="shield-check" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Safe Zone Status</p>
                <p class="text-lg font-bold text-slate-800 dark:text-white">Active & Verified</p>
            </div>
        </div>

        <!-- Nearby Officers -->
        <div class="glass p-5 rounded-2xl flex items-center gap-4 border border-white/20 dark:border-slate-800/80">
            <div class="w-12 h-12 rounded-xl bg-blue-500/10 dark:bg-blue-500/20 text-blue-500 flex items-center justify-center">
                <i data-lucide="user-check" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Active Patrols</p>
                <p class="text-lg font-bold text-slate-800 dark:text-white">4 Officers Nearby</p>
            </div>
        </div>

        <!-- Today's Alerts -->
        <div class="glass p-5 rounded-2xl flex items-center gap-4 border border-white/20 dark:border-slate-800/80">
            <div class="w-12 h-12 rounded-xl bg-amber-500/10 dark:bg-amber-500/20 text-amber-500 flex items-center justify-center">
                <i data-lucide="bell" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Today's Alerts</p>
                <p class="text-lg font-bold text-slate-800 dark:text-white">1 Advisory</p>
            </div>
        </div>

        <!-- Risk Index -->
        <div class="glass p-5 rounded-2xl flex items-center gap-4 border border-white/20 dark:border-slate-800/80">
            <div class="w-12 h-12 rounded-xl bg-indigo-500/10 dark:bg-indigo-500/20 text-indigo-500 flex items-center justify-center">
                <i data-lucide="activity" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">AI Risk Index</p>
                <p class="text-lg font-bold text-slate-800 dark:text-white">Low Risk (8%)</p>
            </div>
        </div>
    </div>

    <!-- Main Dashboard Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Interactive Map Card -->
        <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <div class="flex justify-between items-center">
                <h2 class="font-bold text-lg flex items-center gap-2">
                    <i data-lucide="map" class="text-blue-500 w-5 h-5"></i> Interactive Campus Safety Map
                </h2>
                <a href="/student/location/" class="text-xs text-blue-500 hover:underline font-semibold">Open Live Tracker</a>
            </div>
            <div id="map-container" class="h-80 w-full rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden relative z-10"></div>
        </div>

        <!-- Quick Actions & Alerts Sidebar -->
        <div class="space-y-6">
            <!-- Advisory Card -->
            <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80 bg-gradient-to-b from-amber-500/5 to-transparent">
                <h3 class="font-bold text-sm text-amber-500 flex items-center gap-2 mb-3">
                    <i data-lucide="info" class="w-4 h-4"></i> Today's Advisory
                </h3>
                <div class="p-3 bg-amber-500/10 rounded-xl border border-amber-500/20 text-xs text-amber-700 dark:text-amber-300">
                    <p class="font-semibold">Maintenance Work near Central Lawn</p>
                    <p class="mt-1 opacity-80">Lighting upgrades are being installed tonight between 8 PM and 11 PM. Use detour paths.</p>
                </div>
            </div>

            <!-- Quick Actions -->
            <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80">
                <h3 class="font-bold text-sm flex items-center gap-2 mb-4">
                    <i data-lucide="sparkles" class="text-indigo-500 w-4 h-4"></i> Quick Utilities
                </h3>
                <div class="grid grid-cols-2 gap-3">
                    <a href="/student/report/" class="flex flex-col items-center justify-center p-4 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/50 dark:border-slate-800/50">
                        <i data-lucide="megaphone" class="w-5 h-5 text-blue-500 mb-2"></i>
                        <span class="text-xs font-bold">Report Threat</span>
                    </a>
                    <a href="/student/contacts/" class="flex flex-col items-center justify-center p-4 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/50 dark:border-slate-800/50">
                        <i data-lucide="phone-call" class="w-5 h-5 text-emerald-500 mb-2"></i>
                        <span class="text-xs font-bold">Emergencies</span>
                    </a>
                    <a href="/student/career-guidance/" class="flex flex-col items-center justify-center p-4 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/50 dark:border-slate-800/50">
                        <i data-lucide="compass" class="w-5 h-5 text-indigo-500 mb-2"></i>
                        <span class="text-xs font-bold">Career AI</span>
                    </a>
                    <a href="/student/scholarships/" class="flex flex-col items-center justify-center p-4 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/50 dark:border-slate-800/50">
                        <i data-lucide="graduation-cap" class="w-5 h-5 text-amber-500 mb-2"></i>
                        <span class="text-xs font-bold">Scholarships</span>
                    </a>
                </div>
            </div>
        </div>
    </div>

    <!-- Recent Activities & Profile Summary -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Recent Activities -->
        <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80 lg:col-span-2">
            <h3 class="font-bold text-lg mb-4 flex items-center gap-2">
                <i data-lucide="history" class="text-blue-500 w-5 h-5"></i> Recent Safe Guard Activities
            </h3>
            <div class="space-y-3">
                <div class="flex items-center justify-between p-3.5 bg-slate-100/50 dark:bg-slate-900/40 rounded-xl border border-slate-200/30 dark:border-slate-800/30">
                    <div class="flex items-center gap-3">
                        <span class="w-2.5 h-2.5 bg-emerald-500 rounded-full"></span>
                        <div>
                            <p class="text-xs font-bold">Safe Route Request</p>
                            <p class="text-[10px] text-slate-400">Science Block to Dorm Room 4B</p>
                        </div>
                    </div>
                    <span class="text-xs text-slate-400">Completed yesterday</span>
                </div>
                <div class="flex items-center justify-between p-3.5 bg-slate-100/50 dark:bg-slate-900/40 rounded-xl border border-slate-200/30 dark:border-slate-800/30">
                    <div class="flex items-center gap-3">
                        <span class="w-2.5 h-2.5 bg-blue-500 rounded-full"></span>
                        <div>
                            <p class="text-xs font-bold">Incident Report Filed</p>
                            <p class="text-[10px] text-slate-400">Minor: Lost Wallet at Sports Complex</p>
                        </div>
                    </div>
                    <span class="text-xs text-slate-400">3 days ago</span>
                </div>
            </div>
        </div>

        <!-- Profile Summary Card -->
        <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80 flex flex-col items-center text-center">
            <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=256&auto=format&fit=crop" alt="Alex Carter" class="w-20 h-20 rounded-full border-2 border-blue-500 object-cover shadow-xl">
            <h4 class="mt-4 font-bold text-lg text-slate-800 dark:text-white">Alex Carter</h4>
            <p class="text-xs text-slate-400 uppercase tracking-wider font-semibold">Computer Science Department</p>
            <p class="text-xs text-slate-500 mt-1">Year 3 Student</p>
            
            <div class="w-full grid grid-cols-2 gap-2 mt-6">
                <div class="p-3 bg-slate-100 dark:bg-slate-900/50 rounded-xl border border-slate-200/30 dark:border-slate-800/30">
                    <p class="text-[10px] text-slate-400 uppercase font-semibold">Blood Group</p>
                    <p class="text-sm font-bold text-red-500 mt-0.5">O Positive</p>
                </div>
                <div class="p-3 bg-slate-100 dark:bg-slate-900/50 rounded-xl border border-slate-200/30 dark:border-slate-800/30">
                    <p class="text-[10px] text-slate-400 uppercase font-semibold">Contact Sync</p>
                    <p class="text-sm font-bold text-emerald-500 mt-0.5">Linked (3)</p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
    document.addEventListener("DOMContentLoaded", () => {
        // Initialize interactive Leaflet map
        const map = L.map('map-container').setView([23.0225, 72.5714], 16); // Center on campus coordinates
        
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '© OpenStreetMap'
        }).addTo(map);

        // Custom emergency styles and markers
        const safeZoneCircle = L.circle([23.0225, 72.5714], {
            color: '#10b981',
            fillColor: '#10b981',
            fillOpacity: 0.15,
            radius: 120
        }).addTo(map);
        safeZoneCircle.bindPopup("<b>Main Campus Safe Zone</b><br>Active Guard Patrol Coverage.");

        // Marker for student
        const studentIcon = L.divIcon({
            html: '<div class="w-4 h-4 bg-blue-500 rounded-full border-2 border-white ring-4 ring-blue-500/30"></div>',
            className: 'custom-student-marker',
            iconSize: [16, 16]
        });
        L.marker([23.0220, 72.5710], {icon: studentIcon}).addTo(map).bindPopup("<b>Your Location</b>").openPopup();

        // Marker for active security officer
        const officerIcon = L.divIcon({
            html: '<div class="w-4 h-4 bg-emerald-500 rounded-full border-2 border-white ring-4 ring-emerald-500/30 animate-pulse"></div>',
            className: 'custom-officer-marker',
            iconSize: [16, 16]
        });
        L.marker([23.0232, 72.5720], {icon: officerIcon}).addTo(map).bindPopup("<b>Officer Martinez</b><br>Active Patrol (50m away)");
    });
</script>
{% endblock %}
"""

# Write dashboard.html
with open('templates/student/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(dashboard_html)

# ----------------- STUDENT: SOS -----------------
sos_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | SOS Emergency{% endblock %}
{% block content %}
<div class="max-w-2xl mx-auto py-6">
    <div class="glass rounded-3xl p-6 md:p-8 border border-white/20 dark:border-slate-800/80 shadow-2xl space-y-8 relative overflow-hidden">
        
        <div class="absolute -top-24 -left-24 w-48 h-48 bg-red-600/10 rounded-full blur-3xl animate-pulse"></div>
        <div class="absolute -bottom-24 -right-24 w-48 h-48 bg-amber-600/10 rounded-full blur-3xl animate-pulse"></div>

        <div class="text-center space-y-2">
            <h1 class="text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">SOS EMERGENCY ALERT</h1>
            <p class="text-sm text-slate-500 dark:text-slate-400">Instantly request backup, rescue, or urgent safety intervention.</p>
        </div>

        <!-- BIG SOS BUTTON INTERACTIVE AREA -->
        <div class="flex flex-col items-center justify-center py-6" id="sos-trigger-area">
            <button onclick="startCountdown()" class="w-48 h-48 rounded-full bg-gradient-to-tr from-red-600 to-rose-500 text-white font-black text-3xl flex items-center justify-center shadow-2xl shadow-red-500/40 hover:shadow-red-500/60 hover:scale-105 active:scale-95 transition-all duration-300 border-8 border-red-500/20 pulse-danger" id="sos-button">
                SOS
            </button>
            <p class="text-xs text-slate-400 dark:text-slate-500 mt-4 uppercase tracking-widest font-bold" id="sos-tip">Tap to initiate countdown</p>
        </div>

        <!-- COUNTDOWN TIMER (HIDDEN INITIALLY) -->
        <div class="hidden flex-col items-center justify-center py-6 space-y-4" id="countdown-area">
            <div class="text-6xl font-black text-red-500 tracking-tight" id="countdown-timer">5</div>
            <p class="text-sm font-bold text-slate-700 dark:text-slate-300">Sending emergency alert to security headquarters...</p>
            <button onclick="cancelSOS()" class="px-6 py-2.5 bg-slate-200 hover:bg-slate-300 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-800 dark:text-white rounded-xl text-xs font-bold tracking-wider transition-all">
                CANCEL ALARM
            </button>
        </div>

        <!-- EMERGENCY TYPE SELECTOR -->
        <div class="space-y-4" id="sos-config-area">
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-500 dark:text-slate-400">Emergency Type</h3>
            <div class="grid grid-cols-2 sm:grid-cols-3 gap-3">
                <button onclick="selectEmergencyType('Medical', this)" class="sos-type-btn flex items-center gap-3 p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/40 dark:bg-slate-900/30 hover:bg-slate-100 dark:hover:bg-slate-800/40 text-left transition-all">
                    <i data-lucide="heart-handshake" class="w-5 h-5 text-red-500"></i>
                    <span class="text-xs font-bold">Medical</span>
                </button>
                <button onclick="selectEmergencyType('Fire', this)" class="sos-type-btn flex items-center gap-3 p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/40 dark:bg-slate-900/30 hover:bg-slate-100 dark:hover:bg-slate-800/40 text-left transition-all">
                    <i data-lucide="flame" class="w-5 h-5 text-orange-500"></i>
                    <span class="text-xs font-bold">Fire</span>
                </button>
                <button onclick="selectEmergencyType('Bullying', this)" class="sos-type-btn flex items-center gap-3 p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/40 dark:bg-slate-900/30 hover:bg-slate-100 dark:hover:bg-slate-800/40 text-left transition-all">
                    <i data-lucide="shield-alert" class="w-5 h-5 text-amber-500"></i>
                    <span class="text-xs font-bold">Bullying</span>
                </button>
                <button onclick="selectEmergencyType('Accident', this)" class="sos-type-btn flex items-center gap-3 p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/40 dark:bg-slate-900/30 hover:bg-slate-100 dark:hover:bg-slate-800/40 text-left transition-all">
                    <i data-lucide="car-front" class="w-5 h-5 text-blue-500"></i>
                    <span class="text-xs font-bold">Accident</span>
                </button>
                <button onclick="selectEmergencyType('Harassment', this)" class="sos-type-btn flex items-center gap-3 p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/40 dark:bg-slate-900/30 hover:bg-slate-100 dark:hover:bg-slate-800/40 text-left transition-all">
                    <i data-lucide="frown" class="w-5 h-5 text-indigo-500"></i>
                    <span class="text-xs font-bold">Harassment</span>
                </button>
                <button onclick="selectEmergencyType('Security Threat', this)" class="sos-type-btn flex items-center gap-3 p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white/40 dark:bg-slate-900/30 hover:bg-slate-100 dark:hover:bg-slate-800/40 text-left transition-all select-all">
                    <i data-lucide="skull" class="w-5 h-5 text-violet-500"></i>
                    <span class="text-xs font-bold">Security Threat</span>
                </button>
            </div>

            <!-- SETTINGS & TOGGLES -->
            <div class="pt-4 border-t border-slate-200/50 dark:border-slate-800/50 space-y-4">
                <div class="flex items-center justify-between">
                    <div>
                        <h4 class="text-sm font-bold text-slate-800 dark:text-white">Share Live Location</h4>
                        <p class="text-xs text-slate-400">Stream precise coordinates dynamically.</p>
                    </div>
                    <label class="relative inline-flex items-center cursor-pointer">
                        <input type="checkbox" id="location-toggle" checked class="sr-only peer">
                        <div class="w-11 h-6 bg-slate-200 dark:bg-slate-700 rounded-full peer peer-focus:ring-4 peer-focus:ring-red-500/20 peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-0.5 after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-red-500"></div>
                    </label>
                </div>

                <div class="flex items-center justify-between">
                    <div>
                        <h4 class="text-sm font-bold text-slate-800 dark:text-white">Notify Emergency Contacts</h4>
                        <p class="text-xs text-slate-400">Send instant SMS broadcast.</p>
                    </div>
                    <label class="relative inline-flex items-center cursor-pointer">
                        <input type="checkbox" checked class="sr-only peer">
                        <div class="w-11 h-6 bg-slate-200 dark:bg-slate-700 rounded-full peer peer-focus:ring-4 peer-focus:ring-red-500/20 peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-0.5 after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-red-500"></div>
                    </label>
                </div>
            </div>

            <!-- SEND FORCE BUTTON -->
            <button onclick="triggerSOSDirect()" class="w-full py-4 bg-gradient-to-r from-red-600 to-rose-600 hover:from-red-500 hover:to-rose-500 text-white font-bold rounded-xl text-sm uppercase tracking-wider shadow-lg shadow-red-500/25 transition-all">
                Send Direct Alert Now
            </button>
        </div>
    </div>
</div>

<script>
    let countdown;
    let secondsLeft = 5;
    let selectedType = 'Security Threat';

    function selectEmergencyType(type, buttonElement) {
        selectedType = type;
        const buttons = document.querySelectorAll('.sos-type-btn');
        buttons.forEach(btn => {
            btn.classList.remove('border-red-500', 'bg-red-500/10');
        });
        buttonElement.classList.add('border-red-500', 'bg-red-500/10');
        showToast(`Emergency category set to: ${type}`, "info");
    }

    function startCountdown() {
        document.getElementById('sos-trigger-area').classList.add('hidden');
        document.getElementById('countdown-area').classList.remove('hidden');
        
        secondsLeft = 5;
        document.getElementById('countdown-timer').innerText = secondsLeft;

        countdown = setInterval(() => {
            secondsLeft--;
            document.getElementById('countdown-timer').innerText = secondsLeft;
            
            if (secondsLeft <= 0) {
                clearInterval(countdown);
                triggerSOSDirect();
            }
        }, 1000);
    }

    function cancelSOS() {
        clearInterval(countdown);
        document.getElementById('countdown-area').classList.add('hidden');
        document.getElementById('sos-trigger-area').classList.remove('hidden');
        showToast("SOS Alert Cancelled.", "warning");
    }

    function triggerSOSDirect() {
        clearInterval(countdown);
        document.getElementById('countdown-area').classList.add('hidden');
        document.getElementById('sos-trigger-area').classList.remove('hidden');
        
        const locShared = document.getElementById('location-toggle').checked;
        showToast(`CRITICAL: ${selectedType} SOS dispatched! location sharing: ${locShared ? 'ON' : 'OFF'}`, "danger");
    }
</script>
{% endblock %}
"""

# Write sos.html
with open('templates/student/sos.html', 'w', encoding='utf-8') as f:
    f.write(sos_html)

# ----------------- STUDENT: REPORT INCIDENT -----------------
report_incident_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Report Incident{% endblock %}
{% block content %}
<div class="max-w-2xl mx-auto py-6">
    <div class="glass rounded-3xl p-6 md:p-8 border border-white/20 dark:border-slate-800/80 shadow-2xl space-y-6">
        
        <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
            <div>
                <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">Report Incident</h1>
                <p class="text-xs text-slate-500 dark:text-slate-400">File a threat, damage, or incident report with security.</p>
            </div>
            <div class="flex items-center gap-2">
                <i data-lucide="megaphone" class="w-6 h-6 text-blue-500"></i>
            </div>
        </div>

        <form class="space-y-4" onsubmit="submitReport(event)">
            <!-- Incident Category -->
            <div>
                <label class="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">Incident Category</label>
                <select id="report-category" class="w-full px-4 py-3 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm">
                    <option value="bullying">Bullying or Harassment</option>
                    <option value="theft">Theft or Robbery</option>
                    <option value="damage">Property Damage or Vandalism</option>
                    <option value="suspicious">Suspicious Behavior / Trespassing</option>
                    <option value="medical">Medical or Accident Hazard</option>
                    <option value="other">Other / Maintenance Issue</option>
                </select>
            </div>

            <!-- Description -->
            <div>
                <label class="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">Detailed Description</label>
                <textarea rows="4" required class="w-full px-4 py-3 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="Please describe what happened, naming locations, people involved, or hazard details..."></textarea>
            </div>

            <!-- Media Upload mock grids -->
            <div class="grid grid-cols-2 gap-4">
                <div>
                    <label class="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">Upload Image</label>
                    <label class="flex flex-col items-center justify-center p-4 rounded-xl border border-dashed border-slate-300 dark:border-slate-700 bg-white/10 dark:bg-slate-900/10 hover:bg-slate-100 dark:hover:bg-slate-800/40 cursor-pointer transition-all">
                        <i data-lucide="image" class="w-5 h-5 text-slate-400 mb-1"></i>
                        <span class="text-[10px] text-slate-400">Click to browse file</span>
                        <input type="file" accept="image/*" class="sr-only">
                    </label>
                </div>
                <div>
                    <label class="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">Upload Video</label>
                    <label class="flex flex-col items-center justify-center p-4 rounded-xl border border-dashed border-slate-300 dark:border-slate-700 bg-white/10 dark:bg-slate-900/10 hover:bg-slate-100 dark:hover:bg-slate-800/40 cursor-pointer transition-all">
                        <i data-lucide="video" class="w-5 h-5 text-slate-400 mb-1"></i>
                        <span class="text-[10px] text-slate-400">Click to browse file</span>
                        <input type="file" accept="video/*" class="sr-only">
                    </label>
                </div>
            </div>

            <!-- Severity slider -->
            <div>
                <label class="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">Severity Level</label>
                <div class="flex justify-between items-center gap-4">
                    <input type="range" min="1" max="3" value="2" id="severity-slider" class="w-full h-2 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-blue-500">
                    <span id="severity-label" class="px-3 py-1 bg-amber-500/20 text-amber-500 border border-amber-500/20 rounded-lg font-bold text-xs">MEDIUM</span>
                </div>
            </div>

            <!-- Location info -->
            <div>
                <label class="block text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">Incident Location</label>
                <div class="relative">
                    <input type="text" required class="w-full px-4 py-3 pl-11 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-slate-800 dark:text-white transition-all text-sm" placeholder="e.g. Science Auditorium Corridor">
                    <i data-lucide="map-pin" class="absolute left-4 top-3.5 w-4.5 h-4.5 text-slate-400"></i>
                </div>
            </div>

            <!-- Anonymous Option -->
            <div class="flex items-center justify-between p-4 bg-slate-100/50 dark:bg-slate-900/30 rounded-xl border border-slate-200/50 dark:border-slate-800/50">
                <div>
                    <h4 class="text-xs font-bold text-slate-800 dark:text-white">Report Anonymously</h4>
                    <p class="text-[10px] text-slate-400">Hide your student identity from staff logs.</p>
                </div>
                <label class="relative inline-flex items-center cursor-pointer">
                    <input type="checkbox" id="anonymous-toggle" class="sr-only peer">
                    <div class="w-11 h-6 bg-slate-200 dark:bg-slate-700 rounded-full peer peer-focus:ring-4 peer-focus:ring-blue-500/20 peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-0.5 after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-blue-600"></div>
                </label>
            </div>

            <!-- Submit Button -->
            <button type="submit" class="w-full py-4 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold rounded-xl text-sm uppercase tracking-wider shadow-lg shadow-blue-500/20 hover:shadow-blue-500/35 transition-all">
                Submit Report
            </button>
        </form>
    </div>
</div>

<script>
    const slider = document.getElementById('severity-slider');
    const label = document.getElementById('severity-label');

    slider.addEventListener('input', (e) => {
        const val = e.target.value;
        if(val == 1) {
            label.innerText = 'LOW';
            label.className = 'px-3 py-1 bg-emerald-500/20 text-emerald-500 border border-emerald-500/20 rounded-lg font-bold text-xs';
        } else if(val == 2) {
            label.innerText = 'MEDIUM';
            label.className = 'px-3 py-1 bg-amber-500/20 text-amber-500 border border-amber-500/20 rounded-lg font-bold text-xs';
        } else if(val == 3) {
            label.innerText = 'HIGH';
            label.className = 'px-3 py-1 bg-red-500/20 text-red-500 border border-red-500/20 rounded-lg font-bold text-xs';
        }
    });

    function submitReport(e) {
        e.preventDefault();
        const anon = document.getElementById('anonymous-toggle').checked;
        const cat = document.getElementById('report-category').value;
        showToast(`Incident filed as ${cat.toUpperCase()} (Anonymous: ${anon})`, "success");
    }
</script>
{% endblock %}
"""

# Write report_incident.html
with open('templates/student/report_incident.html', 'w', encoding='utf-8') as f:
    f.write(report_incident_html)

# ----------------- STUDENT: LIVE LOCATION -----------------
live_location_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Live Tracking{% endblock %}
{% block extra_head %}
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Live Tracking & Safety Navigation</h1>
            <p class="text-xs text-slate-400">Share your location in real-time or follow safe campus walking paths.</p>
        </div>
        <div>
            <button onclick="toggleShareLocation()" id="share-loc-btn" class="flex items-center gap-2 px-5 py-3 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold uppercase tracking-wider shadow-lg shadow-blue-500/20 transition-all">
                <i data-lucide="radio" class="w-4 h-4 animate-ping"></i> START SHARING LOCATION
            </button>
        </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Map View -->
        <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <div id="live-map" class="h-96 w-full rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden relative z-10"></div>
        </div>

        <!-- Sidebar list: Nearby security and safe paths -->
        <div class="space-y-6">
            <!-- Current Location Card -->
            <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80">
                <h3 class="font-bold text-sm flex items-center gap-2 mb-3">
                    <i data-lucide="navigation" class="w-4 h-4 text-blue-500"></i> Your Location Details
                </h3>
                <div class="space-y-2 text-xs">
                    <div class="flex justify-between py-1.5 border-b border-slate-200/50 dark:border-slate-800/50">
                        <span class="text-slate-400">Current Building</span>
                        <span class="font-bold text-slate-800 dark:text-slate-200">Science Block</span>
                    </div>
                    <div class="flex justify-between py-1.5 border-b border-slate-200/50 dark:border-slate-800/50">
                        <span class="text-slate-400">Coordinates</span>
                        <span class="font-mono text-[10px] text-slate-800 dark:text-slate-200">23.0220 N, 72.5710 E</span>
                    </div>
                    <div class="flex justify-between py-1.5">
                        <span class="text-slate-400">GPS Accuracy</span>
                        <span class="font-bold text-emerald-500">High (±3m)</span>
                    </div>
                </div>
            </div>

            <!-- Nearby Security Officers -->
            <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80">
                <h3 class="font-bold text-sm flex items-center gap-2 mb-4">
                    <i data-lucide="shield" class="w-4 h-4 text-emerald-500"></i> Nearby Patrol Staff
                </h3>
                <div class="space-y-3">
                    <div class="flex items-center justify-between text-xs">
                        <div class="flex items-center gap-2">
                            <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                            <p class="font-semibold text-slate-800 dark:text-slate-200">Officer Martinez</p>
                        </div>
                        <span class="text-slate-400">50m away</span>
                    </div>
                    <div class="flex items-center justify-between text-xs">
                        <div class="flex items-center gap-2">
                            <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
                            <p class="font-semibold text-slate-800 dark:text-slate-200">Officer Henderson</p>
                        </div>
                        <span class="text-slate-400">120m away</span>
                    </div>
                </div>
            </div>

            <!-- Safe Route Indicator -->
            <div class="glass rounded-3xl p-5 border border-white/20 dark:border-slate-800/80 bg-gradient-to-tr from-emerald-500/5 to-transparent">
                <h3 class="font-bold text-sm text-emerald-500 flex items-center gap-2 mb-2">
                    <i data-lucide="footprints" class="w-4 h-4"></i> Smart Safe Route
                </h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Walkway lighting audit status along suggested paths:</p>
                <div class="mt-3 p-3 bg-emerald-500/10 border border-emerald-500/20 text-[11px] text-emerald-700 dark:text-emerald-300 rounded-xl">
                    <p class="font-bold">Lit Pathway Active</p>
                    <p class="mt-0.5 opacity-80">Path to Dormitory 4B has 100% active streetlights and camera coverage.</p>
                </div>
            </div>
        </div>
    </div>
</div>

<script>
    let isSharing = false;
    let map;

    document.addEventListener("DOMContentLoaded", () => {
        // Initialize interactive Leaflet map
        map = L.map('live-map').setView([23.0225, 72.5714], 16);
        
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '© OpenStreetMap'
        }).addTo(map);

        // Add markers
        const studentIcon = L.divIcon({
            html: '<div class="w-4 h-4 bg-blue-500 rounded-full border-2 border-white ring-4 ring-blue-500/30"></div>',
            className: 'custom-student-marker',
            iconSize: [16, 16]
        });
        const stMarker = L.marker([23.0220, 72.5710], {icon: studentIcon}).addTo(map).bindPopup("<b>Your Location</b>").openPopup();

        // Plot path
        const routePoints = [
            [23.0220, 72.5710],
            [23.0223, 72.5715],
            [23.0230, 72.5722],
            [23.0235, 72.5728]
        ];
        L.polyline(routePoints, {color: '#10b981', weight: 5, dashArray: '8, 8'}).addTo(map).bindPopup("Suggested Safe Pathway");
    });

    function toggleShareLocation() {
        const btn = document.getElementById('share-loc-btn');
        if(!isSharing) {
            isSharing = true;
            btn.innerHTML = `<i data-lucide="square" class="w-4 h-4"></i> STOP SHARING LOCATION`;
            btn.className = `flex items-center gap-2 px-5 py-3 bg-red-600 hover:bg-red-500 text-white rounded-xl text-xs font-bold uppercase tracking-wider shadow-lg shadow-red-500/20 transition-all`;
            showToast("Live location broadcast started. Guards can view your coords.", "success");
        } else {
            isSharing = false;
            btn.innerHTML = `<i data-lucide="radio" class="w-4 h-4 animate-ping"></i> START SHARING LOCATION`;
            btn.className = `flex items-center gap-2 px-5 py-3 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold uppercase tracking-wider shadow-lg shadow-blue-500/20 transition-all`;
            showToast("Live location broadcast stopped.", "warning");
        }
        lucide.createIcons();
    }
</script>
{% endblock %}
"""

# Write live_location.html
with open('templates/student/live_location.html', 'w', encoding='utf-8') as f:
    f.write(live_location_html)

# ----------------- STUDENT: EMERGENCY CONTACTS -----------------
emergency_contacts_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Emergency Contacts{% endblock %}
{% block content %}
<div class="space-y-6 max-w-4xl mx-auto py-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Emergency Contacts Directory</h1>
            <p class="text-xs text-slate-400">Immediate access to campus police, dispatchers, medical stations, and private circles.</p>
        </div>
        <i data-lucide="phone" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Official Contacts Cards Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Campus Security -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center justify-between">
            <div class="flex items-center gap-4">
                <div class="w-12 h-12 rounded-xl bg-red-500/10 text-red-500 flex items-center justify-center">
                    <i data-lucide="shield-alert" class="w-6 h-6"></i>
                </div>
                <div>
                    <h3 class="font-bold text-sm text-slate-800 dark:text-white">Campus Police & Security</h3>
                    <p class="text-xs text-slate-400 mt-0.5">24/7 Security Patrols</p>
                    <p class="font-mono text-sm font-bold text-red-500 mt-1">+1 (555) 911-3000</p>
                </div>
            </div>
            <a href="tel:+15559113000" class="p-3 bg-red-500/10 hover:bg-red-500/20 text-red-500 rounded-xl transition-all">
                <i data-lucide="phone-call" class="w-5 h-5"></i>
            </a>
        </div>

        <!-- Medical Center -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center justify-between">
            <div class="flex items-center gap-4">
                <div class="w-12 h-12 rounded-xl bg-blue-500/10 text-blue-500 flex items-center justify-center">
                    <i data-lucide="ambulance" class="w-6 h-6"></i>
                </div>
                <div>
                    <h3 class="font-bold text-sm text-slate-800 dark:text-white">Campus Medical Center</h3>
                    <p class="text-xs text-slate-400 mt-0.5">Accidents & Ambulance Dispatch</p>
                    <p class="font-mono text-sm font-bold text-blue-500 mt-1">+1 (555) 911-4000</p>
                </div>
            </div>
            <a href="tel:+15559114000" class="p-3 bg-blue-500/10 hover:bg-blue-500/20 text-blue-500 rounded-xl transition-all">
                <i data-lucide="phone-call" class="w-5 h-5"></i>
            </a>
        </div>

        <!-- Fire Department -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center justify-between">
            <div class="flex items-center gap-4">
                <div class="w-12 h-12 rounded-xl bg-orange-500/10 text-orange-500 flex items-center justify-center">
                    <i data-lucide="flame" class="w-6 h-6"></i>
                </div>
                <div>
                    <h3 class="font-bold text-sm text-slate-800 dark:text-white">Fire Dispatch Station</h3>
                    <p class="text-xs text-slate-400 mt-0.5">Fires & Hazmat Safety</p>
                    <p class="font-mono text-sm font-bold text-orange-500 mt-1">+1 (555) 911-5000</p>
                </div>
            </div>
            <a href="tel:+15559115000" class="p-3 bg-orange-500/10 hover:bg-orange-500/20 text-orange-500 rounded-xl transition-all">
                <i data-lucide="phone-call" class="w-5 h-5"></i>
            </a>
        </div>

        <!-- Mental Health Hotline -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center justify-between">
            <div class="flex items-center gap-4">
                <div class="w-12 h-12 rounded-xl bg-indigo-500/10 text-indigo-500 flex items-center justify-center">
                    <i data-lucide="smile" class="w-6 h-6"></i>
                </div>
                <div>
                    <h3 class="font-bold text-sm text-slate-800 dark:text-white">Crisis counseling & Care</h3>
                    <p class="text-xs text-slate-400 mt-0.5">Stress, anxiety, & mental wellness support</p>
                    <p class="font-mono text-sm font-bold text-indigo-500 mt-1">+1 (555) 911-8888</p>
                </div>
            </div>
            <a href="tel:+15559118888" class="p-3 bg-indigo-500/10 hover:bg-indigo-500/20 text-indigo-500 rounded-xl transition-all">
                <i data-lucide="phone-call" class="w-5 h-5"></i>
            </a>
        </div>
    </div>

    <!-- Personal Emergency Circle section -->
    <div class="glass rounded-3xl p-5 md:p-6 border border-white/20 dark:border-slate-800/80 space-y-4">
        <div class="flex justify-between items-center pb-2 border-b border-slate-200/50 dark:border-slate-800/50">
            <h2 class="font-bold text-lg flex items-center gap-2">
                <i data-lucide="users" class="text-blue-500 w-5 h-5"></i> Personal Emergency Contacts
            </h2>
            <button onclick="openAddContactModal()" class="flex items-center gap-1.5 px-3.5 py-1.5 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-xs font-bold transition-all">
                <i data-lucide="plus" class="w-3.5 h-3.5"></i> Add New
            </button>
        </div>

        <div class="divide-y divide-slate-100 dark:divide-slate-800/60" id="personal-contacts-list">
            <!-- Contact 1 -->
            <div class="flex items-center justify-between py-4">
                <div>
                    <h4 class="font-semibold text-sm">Marcus Carter</h4>
                    <p class="text-xs text-slate-400">Father | Guardian</p>
                    <p class="font-mono text-xs text-slate-500 mt-1">+1 (555) 123-4567</p>
                </div>
                <div class="flex gap-2">
                    <a href="tel:+15551234567" class="p-2.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 rounded-lg text-slate-600 dark:text-slate-300">
                        <i data-lucide="phone" class="w-4 h-4"></i>
                    </a>
                    <button onclick="removeContact(this)" class="p-2.5 bg-red-500/10 hover:bg-red-500/20 rounded-lg text-red-500">
                        <i data-lucide="trash-2" class="w-4 h-4"></i>
                    </button>
                </div>
            </div>
            <!-- Contact 2 -->
            <div class="flex items-center justify-between py-4">
                <div>
                    <h4 class="font-semibold text-sm">Elena Carter</h4>
                    <p class="text-xs text-slate-400">Mother | Guardian</p>
                    <p class="font-mono text-xs text-slate-500 mt-1">+1 (555) 765-4321</p>
                </div>
                <div class="flex gap-2">
                    <a href="tel:+15557654321" class="p-2.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 rounded-lg text-slate-600 dark:text-slate-300">
                        <i data-lucide="phone" class="w-4 h-4"></i>
                    </a>
                    <button onclick="removeContact(this)" class="p-2.5 bg-red-500/10 hover:bg-red-500/20 rounded-lg text-red-500">
                        <i data-lucide="trash-2" class="w-4 h-4"></i>
                    </button>
                </div>
            </div>
        </div>
    </div>
</div>

<!-- Add Contact Modal (Simple Overlay hidden by default) -->
<div id="add-contact-modal" class="hidden fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4">
    <div class="glass w-full max-w-md rounded-3xl p-6 shadow-2xl border border-white/20 dark:border-slate-800/80 space-y-4">
        <h3 class="font-bold text-lg">Add Emergency Contact</h3>
        
        <div class="space-y-3">
            <div>
                <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Full Name</label>
                <input type="text" id="new-contact-name" class="w-full px-4 py-2.5 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm" placeholder="e.g. Sarah Carter">
            </div>
            <div>
                <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Relation</label>
                <input type="text" id="new-contact-relation" class="w-full px-4 py-2.5 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm" placeholder="e.g. Sister">
            </div>
            <div>
                <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Phone Number</label>
                <input type="text" id="new-contact-phone" class="w-full px-4 py-2.5 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm" placeholder="e.g. +1 (555) 111-2222">
            </div>
        </div>

        <div class="flex gap-2 pt-2">
            <button onclick="closeAddContactModal()" class="flex-1 py-2.5 rounded-xl bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 font-bold text-xs">Cancel</button>
            <button onclick="saveContact()" class="flex-1 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-bold text-xs">Save Contact</button>
        </div>
    </div>
</div>

<script>
    function openAddContactModal() {
        document.getElementById('add-contact-modal').classList.remove('hidden');
    }
    function closeAddContactModal() {
        document.getElementById('add-contact-modal').classList.add('hidden');
    }
    function saveContact() {
        const name = document.getElementById('new-contact-name').value;
        const rel = document.getElementById('new-contact-relation').value;
        const phone = document.getElementById('new-contact-phone').value;

        if(!name || !phone) {
            showToast("Please fill all details", "danger");
            return;
        }

        const list = document.getElementById('personal-contacts-list');
        const item = document.createElement('div');
        item.className = "flex items-center justify-between py-4";
        item.innerHTML = `
            <div>
                <h4 class="font-semibold text-sm">${name}</h4>
                <p class="text-xs text-slate-400">${rel}</p>
                <p class="font-mono text-xs text-slate-500 mt-1">${phone}</p>
            </div>
            <div class="flex gap-2">
                <a href="tel:${phone}" class="p-2.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 rounded-lg text-slate-600 dark:text-slate-300">
                    <i data-lucide="phone" class="w-4 h-4"></i>
                </a>
                <button onclick="removeContact(this)" class="p-2.5 bg-red-500/10 hover:bg-red-500/20 rounded-lg text-red-500">
                    <i data-lucide="trash-2" class="w-4 h-4"></i>
                </button>
            </div>
        `;
        list.appendChild(item);
        lucide.createIcons();
        closeAddContactModal();
        showToast("Contact added successfully.", "success");
    }

    function removeContact(button) {
        button.closest('.flex.items-center').remove();
        showToast("Contact removed.", "warning");
    }
</script>
{% endblock %}
"""

# Write emergency_contacts.html
with open('templates/student/emergency_contacts.html', 'w', encoding='utf-8') as f:
    f.write(emergency_contacts_html)

print("Created student dashboard, SOS, report incident, location and contacts.")
