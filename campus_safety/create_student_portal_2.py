import os

os.makedirs('templates/student', exist_ok=True)

# ----------------- STUDENT: NOTIFICATIONS -----------------
notifications_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Notifications{% endblock %}
{% block content %}
<div class="max-w-3xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Campus Alerts & Notifications</h1>
            <p class="text-xs text-slate-400">Emergency notifications, weather advisories, and system warnings.</p>
        </div>
        <button onclick="clearAllNotifications()" class="text-xs font-semibold text-blue-500 hover:underline">Clear All</button>
    </div>

    <div class="space-y-3" id="notifications-list">
        <!-- Critical SOS -->
        <div class="glass p-5 rounded-2xl border border-red-500/20 bg-gradient-to-r from-red-500/5 to-transparent flex gap-4">
            <div class="w-10 h-10 rounded-xl bg-red-500/10 text-red-500 flex items-center justify-center flex-shrink-0 animate-pulse">
                <i data-lucide="alert-octagon" class="w-5 h-5"></i>
            </div>
            <div class="flex-1">
                <div class="flex justify-between items-start">
                    <h4 class="font-bold text-sm text-red-500">SOS ALERT ACTIVATED</h4>
                    <span class="text-[10px] text-slate-400">10 mins ago</span>
                </div>
                <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">An SOS emergency alert has been raised at the Science Block. Emergency services have been dispatched. Avoid the area.</p>
            </div>
        </div>

        <!-- Weather Advisory -->
        <div class="glass p-5 rounded-2xl border border-amber-500/20 bg-gradient-to-r from-amber-500/5 to-transparent flex gap-4">
            <div class="w-10 h-10 rounded-xl bg-amber-500/10 text-amber-500 flex items-center justify-center flex-shrink-0">
                <i data-lucide="cloud-lightning" class="w-5 h-5"></i>
            </div>
            <div class="flex-1">
                <div class="flex justify-between items-start">
                    <h4 class="font-bold text-sm text-amber-500">WEATHER ADVISORY</h4>
                    <span class="text-[10px] text-slate-400">2 hours ago</span>
                </div>
                <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">Heavy thunderstorm and high wind warning starting from 3 PM. Shuttle services might be delayed.</p>
            </div>
        </div>

        <!-- Maintenance Note -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex gap-4">
            <div class="w-10 h-10 rounded-xl bg-blue-500/10 text-blue-500 flex items-center justify-center flex-shrink-0">
                <i data-lucide="info" class="w-5 h-5"></i>
            </div>
            <div class="flex-1">
                <div class="flex justify-between items-start">
                    <h4 class="font-bold text-sm">PATHWAY UPGRADES</h4>
                    <span class="text-[10px] text-slate-400">1 day ago</span>
                </div>
                <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">Lighting audit has been finished for Library walkway. 5 new LED poles installed.</p>
            </div>
        </div>
    </div>
</div>

<script>
    function clearAllNotifications() {
        document.getElementById('notifications-list').innerHTML = `
            <div class="text-center py-12 text-slate-400">
                <i data-lucide="bell-off" class="w-12 h-12 mx-auto mb-3 opacity-30"></i>
                <p class="text-sm font-medium">No new notifications</p>
            </div>
        `;
        lucide.createIcons();
        showToast("All notifications cleared.", "info");
    }
</script>
{% endblock %}
"""

# Write notifications.html
with open('templates/student/notifications.html', 'w', encoding='utf-8') as f:
    f.write(notifications_html)

# ----------------- STUDENT: AI RISK DETECTION -----------------
ai_risk_detection_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | AI Risk Detection{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">AI Threat & Risk Detection</h1>
            <p class="text-xs text-slate-400">Predictive intelligence and safety threat evaluations powered by ShieldCampus AI.</p>
        </div>
        <div class="px-3 py-1 bg-blue-500/10 border border-blue-500/20 text-blue-500 text-xs font-bold rounded-lg flex items-center gap-1.5">
            <i data-lucide="cpu" class="w-4 h-4 animate-spin"></i> AI Scanner: ACTIVE
        </div>
    </div>

    <!-- AI Overview Widget -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Safety Index Dial -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col items-center justify-center text-center space-y-4">
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400">Current Safety Risk Rating</h3>
            
            <div class="relative w-40 h-40 flex items-center justify-center">
                <!-- Outer Ring -->
                <svg class="w-full h-full transform -rotate-90">
                    <circle cx="80" cy="80" r="70" stroke="currentColor" class="text-slate-200 dark:text-slate-800" stroke-width="12" fill="transparent"/>
                    <circle cx="80" cy="80" r="70" stroke="currentColor" class="text-emerald-500" stroke-width="12" fill="transparent" stroke-dasharray="440" stroke-dashoffset="374"/> <!-- 15% Offset -->
                </svg>
                <div class="absolute flex flex-col items-center">
                    <span class="text-3xl font-black text-slate-800 dark:text-white">15%</span>
                    <span class="text-[10px] text-emerald-500 font-bold uppercase tracking-wider">Very Low Risk</span>
                </div>
            </div>
            
            <p class="text-xs text-slate-400">Based on active patrol counts, low emergency trigger rates, and clear weather patterns.</p>
        </div>

        <!-- Predictive AI Threat Scanner Input -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <h3 class="font-bold text-sm flex items-center gap-2">
                <i data-lucide="search-code" class="text-blue-500 w-5 h-5"></i> Instant Threat Analyzer
            </h3>
            <p class="text-xs text-slate-400">Type a scenario, hazard, or suspicion, and our NLP AI will analyze the risk index and suggest a response plan.</p>
            
            <div class="space-y-3">
                <textarea id="ai-scenario" rows="3" class="w-full px-4 py-3 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm" placeholder="e.g. There is a faulty wiring spark in the Chemistry lab corridor floor..."></textarea>
                <div class="flex justify-between items-center">
                    <span class="text-[10px] text-slate-400">Maximum length: 500 characters</span>
                    <button onclick="analyzeScenario()" class="px-5 py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold transition-all shadow-md shadow-blue-500/10">
                        ANALYZE SCENARIO
                    </button>
                </div>
            </div>

            <!-- Analysis Output Block (Hidden Initially) -->
            <div id="analysis-output" class="hidden p-4 bg-blue-500/10 border border-blue-500/20 rounded-xl space-y-2">
                <div class="flex justify-between items-center text-xs">
                    <span class="font-bold text-blue-500 flex items-center gap-1"><i data-lucide="cpu" class="w-4 h-4"></i> ShieldCampus AI Recommendation</span>
                    <span class="font-mono text-slate-400">RISK: <span class="text-amber-500 font-bold">MEDIUM (62%)</span></span>
                </div>
                <p class="text-xs text-slate-700 dark:text-slate-300">Hazard Class detected: Electrical Hazard. Recommended Action: Exit the corridor immediately. Standard response time target for engineering dispatch is 12 mins. Do not use water fire extinguishers.</p>
            </div>
        </div>
    </div>

    <!-- Threat Map Zone Statuses -->
    <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80">
        <h3 class="font-bold text-lg mb-4 flex items-center gap-2">
            <i data-lucide="map-pin" class="text-blue-500 w-5 h-5"></i> Predictive Risk Heat Zone Directory
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div class="p-4 bg-emerald-500/5 border border-emerald-500/15 rounded-2xl flex justify-between items-center">
                <div>
                    <h4 class="font-bold text-xs">Science Park Campus</h4>
                    <p class="text-[10px] text-slate-400 mt-0.5">High lighting, high patrol presence.</p>
                </div>
                <span class="px-2 py-0.5 bg-emerald-500/20 text-emerald-500 font-bold text-[9px] rounded border border-emerald-500/20">SAFE</span>
            </div>
            <div class="p-4 bg-amber-500/5 border border-amber-500/15 rounded-2xl flex justify-between items-center">
                <div>
                    <h4 class="font-bold text-xs">Parking Area B</h4>
                    <p class="text-[10px] text-slate-400 mt-0.5">Dim lights in Zone 3, patrol delayed.</p>
                </div>
                <span class="px-2 py-0.5 bg-amber-500/20 text-amber-500 font-bold text-[9px] rounded border border-amber-500/20">CAUTION</span>
            </div>
            <div class="p-4 bg-emerald-500/5 border border-emerald-500/15 rounded-2xl flex justify-between items-center">
                <div>
                    <h4 class="font-bold text-xs">Central Academic Block</h4>
                    <p class="text-[10px] text-slate-400 mt-0.5">Heavy foot traffic, fully secure.</p>
                </div>
                <span class="px-2 py-0.5 bg-emerald-500/20 text-emerald-500 font-bold text-[9px] rounded border border-emerald-500/20">SAFE</span>
            </div>
        </div>
    </div>
</div>

<script>
    function analyzeScenario() {
        const scenario = document.getElementById('ai-scenario').value;
        if(!scenario) {
            showToast("Please type a scenario first.", "warning");
            return;
        }
        
        showToast("Analyzing scenario using AI...", "info");
        setTimeout(() => {
            document.getElementById('analysis-output').classList.remove('hidden');
            showToast("Analysis complete.", "success");
        }, 1200);
    }
</script>
{% endblock %}
"""

# Write ai_risk_detection.html
with open('templates/student/ai_risk_detection.html', 'w', encoding='utf-8') as f:
    f.write(ai_risk_detection_html)

# ----------------- STUDENT: CAREER GUIDANCE -----------------
career_guidance_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | AI Career Guidance{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">AI Career Co-Pilot</h1>
            <p class="text-xs text-slate-400">Intelligent job matches, learning roadmaps, and resume insights based on academic safety logs.</p>
        </div>
        <i data-lucide="compass" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Career Stats and Metrics -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <!-- Resume Score Gauge -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col items-center justify-center text-center">
            <h3 class="font-bold text-xs text-slate-400 uppercase tracking-wider mb-4">Resume Fit Score</h3>
            <div class="relative w-32 h-32 flex items-center justify-center">
                <svg class="w-full h-full transform -rotate-90">
                    <circle cx="64" cy="64" r="54" stroke="currentColor" class="text-slate-200 dark:text-slate-800" stroke-width="8" fill="transparent"/>
                    <circle cx="64" cy="64" r="54" stroke="currentColor" class="text-blue-500" stroke-width="8" fill="transparent" stroke-dasharray="339" stroke-dashoffset="68"/> <!-- 80% score -->
                </svg>
                <span class="absolute text-2xl font-black text-slate-800 dark:text-white">80%</span>
            </div>
            <p class="text-xs text-slate-400 mt-4">Resume matches 8 out of 10 keywords for software engineer posts.</p>
        </div>

        <!-- Learning roadmap summary -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 md:col-span-2 space-y-4">
            <h3 class="font-bold text-sm flex items-center gap-2">
                <i data-lucide="milestone" class="text-blue-500 w-5 h-5"></i> Active Skill Recommendations
            </h3>
            
            <div class="space-y-3 text-xs">
                <div>
                    <div class="flex justify-between font-semibold mb-1">
                        <span>Django & REST API Development</span>
                        <span>75% Complete</span>
                    </div>
                    <div class="w-full bg-slate-200 dark:bg-slate-800 h-2 rounded-full overflow-hidden">
                        <div class="bg-blue-500 h-full rounded-full" style="width: 75%"></div>
                    </div>
                </div>
                <div>
                    <div class="flex justify-between font-semibold mb-1">
                        <span>System Architecture Design</span>
                        <span>40% Complete</span>
                    </div>
                    <div class="w-full bg-slate-200 dark:bg-slate-800 h-2 rounded-full overflow-hidden">
                        <div class="bg-indigo-500 h-full rounded-full" style="width: 40%"></div>
                    </div>
                </div>
                <div>
                    <div class="flex justify-between font-semibold mb-1">
                        <span>Database Query Optimization (SQLite/PostgreSQL)</span>
                        <span>90% Complete</span>
                    </div>
                    <div class="w-full bg-slate-200 dark:bg-slate-800 h-2 rounded-full overflow-hidden">
                        <div class="bg-emerald-500 h-full rounded-full" style="width: 90%"></div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Career Roadmap Timeline -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- AI Guidance Recommendations -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <h3 class="font-bold text-lg flex items-center gap-2">
                <i data-lucide="sparkles" class="text-indigo-500 w-5 h-5"></i> Personalized Learning Roadmap
            </h3>
            
            <div class="relative pl-6 border-l border-slate-200 dark:border-slate-800 space-y-6">
                <!-- Step 1 -->
                <div class="relative">
                    <span class="absolute -left-[31px] top-1.5 w-4 h-4 bg-emerald-500 rounded-full border-4 border-white dark:border-slate-900 shadow"></span>
                    <h4 class="font-bold text-sm text-emerald-500">Completed: Fundamental Python and OOP</h4>
                    <p class="text-xs text-slate-400 mt-1">Mastered basic classes, generators, and data structure implementations.</p>
                </div>
                <!-- Step 2 -->
                <div class="relative">
                    <span class="absolute -left-[31px] top-1.5 w-4 h-4 bg-blue-500 rounded-full border-4 border-white dark:border-slate-900 shadow"></span>
                    <h4 class="font-bold text-sm text-blue-500">Ongoing: Django MVC & CRUD projects</h4>
                    <p class="text-xs text-slate-400 mt-1">Implement relational models, forms validation, template rendering, and signals.</p>
                </div>
                <!-- Step 3 -->
                <div class="relative font-medium text-slate-400">
                    <span class="absolute -left-[31px] top-1.5 w-4 h-4 bg-slate-300 dark:bg-slate-800 rounded-full border-4 border-white dark:border-slate-900 shadow"></span>
                    <h4 class="font-bold text-sm">Next: API Integration & Testing pipelines</h4>
                    <p class="text-xs mt-1">Learn Django Rest Framework (DRF), OAuth2 verification, and unittest frameworks.</p>
                </div>
            </div>
        </div>

        <!-- Interview Tips -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-3">
            <h3 class="font-bold text-sm flex items-center gap-2 text-amber-500">
                <i data-lucide="help-circle" class="w-4 h-4"></i> AI Interview Tips
            </h3>
            <div class="p-3 bg-amber-500/5 rounded-xl border border-amber-500/10 text-xs space-y-2">
                <p class="font-bold">Be clear on SQL join details</p>
                <p class="opacity-80">Tech recruiters frequently ask about inner joins vs outer joins and index performance during technical evaluations.</p>
            </div>
            <div class="p-3 bg-indigo-500/5 rounded-xl border border-indigo-500/10 text-xs space-y-2">
                <p class="font-bold">Prepare Django deployment logs</p>
                <p class="opacity-80">Demonstrate knowledge on settings configs (DEBUG=False, ALLOWED_HOSTS) and static file serving mechanisms.</p>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write career_guidance.html
with open('templates/student/career_guidance.html', 'w', encoding='utf-8') as f:
    f.write(career_guidance_html)

# ----------------- STUDENT: JOBS -----------------
jobs_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Jobs Board{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Campus & Off-Campus Jobs</h1>
            <p class="text-xs text-slate-400">Discover internships, campus work-study jobs, and off-campus placements.</p>
        </div>
        
        <!-- Search & Filter Controls -->
        <div class="flex gap-2">
            <input type="text" id="job-search" placeholder="Search title or skill..." class="px-4 py-2 text-xs rounded-lg bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none focus:ring-2 focus:ring-blue-500">
            <select id="job-filter" onchange="filterJobs()" class="px-3 py-2 text-xs rounded-lg bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none">
                <option value="all">All Jobs</option>
                <option value="campus">Campus Jobs</option>
                <option value="internship">Internships</option>
                <option value="offcampus">Off-Campus</option>
            </select>
        </div>
    </div>

    <!-- Jobs Cards Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4" id="jobs-grid">
        <!-- Job 1 -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex flex-col justify-between space-y-4 job-card" data-type="campus">
            <div>
                <div class="flex justify-between items-start">
                    <span class="px-2.5 py-0.5 bg-blue-500/10 text-blue-500 border border-blue-500/20 font-bold text-[9px] rounded uppercase">Campus Job</span>
                    <span class="text-xs font-mono font-bold text-emerald-500">$18/hr</span>
                </div>
                <h3 class="font-bold text-sm text-slate-800 dark:text-white mt-3">Library Assistant Coordinator</h3>
                <p class="text-[10px] text-slate-400 mt-0.5">University Library Dept | Science Campus</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 line-clamp-2">Assist librarians in digital catalog management, book return logs, and front-desk student guidance. 15 hours per week.</p>
            </div>
            <button onclick="applyJob('Library Assistant')" class="w-full py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-xs font-bold transition-all">
                Apply Now
            </button>
        </div>

        <!-- Job 2 -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex flex-col justify-between space-y-4 job-card" data-type="internship">
            <div>
                <div class="flex justify-between items-start">
                    <span class="px-2.5 py-0.5 bg-indigo-500/10 text-indigo-500 border border-indigo-500/20 font-bold text-[9px] rounded uppercase">Internship</span>
                    <span class="text-xs font-mono font-bold text-emerald-500">$35/hr</span>
                </div>
                <h3 class="font-bold text-sm text-slate-800 dark:text-white mt-3">Junior Python Backend Dev</h3>
                <p class="text-[10px] text-slate-400 mt-0.5">IntegrityAI Tech Solutions | Off-Campus (Remote)</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 line-clamp-2">Develop backend services using Django/DRF, configure PostgreSQL schemas, and write robust unit testing suites.</p>
            </div>
            <button onclick="applyJob('Python Developer')" class="w-full py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-xs font-bold transition-all">
                Apply Now
            </button>
        </div>

        <!-- Job 3 -->
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex flex-col justify-between space-y-4 job-card" data-type="offcampus">
            <div>
                <div class="flex justify-between items-start">
                    <span class="px-2.5 py-0.5 bg-amber-500/10 text-amber-500 border border-amber-500/20 font-bold text-[9px] rounded uppercase">Off-Campus</span>
                    <span class="text-xs font-mono font-bold text-emerald-500">Competitive</span>
                </div>
                <h3 class="font-bold text-sm text-slate-800 dark:text-white mt-3">Fullstack Security Engineer</h3>
                <p class="text-[10px] text-slate-400 mt-0.5">Shield Security Group | Downtown Office</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 line-clamp-2">Help build real-time emergency dashboard components, WebSockets event systems, and map integrations.</p>
            </div>
            <button onclick="applyJob('Security Engineer')" class="w-full py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-xs font-bold transition-all">
                Apply Now
            </button>
        </div>
    </div>
</div>

<script>
    function filterJobs() {
        const filterVal = document.getElementById('job-filter').value;
        const cards = document.querySelectorAll('.job-card');
        cards.forEach(card => {
            if(filterVal === 'all' || card.getAttribute('data-type') === filterVal) {
                card.style.display = 'flex';
            } else {
                card.style.display = 'none';
            }
        });
    }

    function applyJob(title) {
        showToast(`Application for "${title}" submitted successfully!`, "success");
    }
</script>
{% endblock %}
"""

# Write jobs.html
with open('templates/student/jobs.html', 'w', encoding='utf-8') as f:
    f.write(jobs_html)

# ----------------- STUDENT: SCHOLARSHIPS -----------------
scholarships_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Scholarships{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Scholarships & Financial Grants</h1>
            <p class="text-xs text-slate-400">Discover active safety grants, merit fellowships, and technical aid awards.</p>
        </div>
        <i data-lucide="award" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Scholarship Card 1 -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col justify-between space-y-4">
            <div class="space-y-3">
                <div class="flex justify-between items-start">
                    <span class="px-2.5 py-0.5 bg-blue-500/10 text-blue-500 border border-blue-500/20 font-bold text-[9px] rounded uppercase">Academic Merit</span>
                    <span class="text-sm font-bold text-emerald-500 font-mono">$5,000/Sem</span>
                </div>
                <h3 class="font-extrabold text-lg">Dean's Technology Excellence Award</h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Offered by Department of Computer Science. Requires GPA above 3.8 and active campus contribution logs.</p>
                <div class="pt-2 text-xs space-y-1">
                    <p class="text-slate-400"><strong class="text-slate-500 dark:text-slate-300">Eligibility:</strong> Third-Year or Fourth-Year CS Major</p>
                    <p class="text-slate-400"><strong class="text-slate-500 dark:text-slate-300">Deadline:</strong> July 30, 2026</p>
                </div>
            </div>
            <button onclick="applyScholarship('Deans Merit Award')" class="w-full py-3 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold transition-all">
                Apply for Grant
            </button>
        </div>

        <!-- Scholarship Card 2 -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col justify-between space-y-4">
            <div class="space-y-3">
                <div class="flex justify-between items-start">
                    <span class="px-2.5 py-0.5 bg-indigo-500/10 text-indigo-500 border border-indigo-500/20 font-bold text-[9px] rounded uppercase">Campus Safety Fund</span>
                    <span class="text-sm font-bold text-emerald-500 font-mono">$2,500/Sem</span>
                </div>
                <h3 class="font-extrabold text-lg">ShieldCampus Leadership Fellowship</h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Awarded to student developers contributing to emergency software platforms or volunteering with medical responders.</p>
                <div class="pt-2 text-xs space-y-1">
                    <p class="text-slate-400"><strong class="text-slate-500 dark:text-slate-300">Eligibility:</strong> All enrolled undergraduate students</p>
                    <p class="text-slate-400"><strong class="text-slate-500 dark:text-slate-300">Deadline:</strong> August 15, 2026</p>
                </div>
            </div>
            <button onclick="applyScholarship('ShieldCampus Fellowship')" class="w-full py-3 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold transition-all">
                Apply for Grant
            </button>
        </div>
    </div>
</div>

<script>
    function applyScholarship(name) {
        showToast(`Scholarship application for "${name}" submitted.`, "success");
    }
</script>
{% endblock %}
"""

# Write scholarships.html
with open('templates/student/scholarships.html', 'w', encoding='utf-8') as f:
    f.write(scholarships_html)

# ----------------- STUDENT: PROFILE -----------------
profile_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Student Profile{% endblock %}
{% block content %}
<div class="max-w-4xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Student Security Profile</h1>
            <p class="text-xs text-slate-400">Manage your medical records, campus details, and emergency logs.</p>
        </div>
        <i data-lucide="user" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <!-- Main card photo and basic info -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col items-center text-center space-y-4">
            <div class="relative">
                <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=256&auto=format&fit=crop" alt="Alex" class="w-28 h-28 rounded-full object-cover border-4 border-blue-500 shadow-2xl">
                <button class="absolute bottom-0 right-0 p-2 bg-blue-600 hover:bg-blue-500 text-white rounded-full shadow-lg">
                    <i data-lucide="camera" class="w-4 h-4"></i>
                </button>
            </div>
            <div>
                <h3 class="font-extrabold text-lg">Alex Carter</h3>
                <p class="text-xs text-slate-400 uppercase tracking-wider font-semibold">Roll: #2026CS88</p>
                <p class="text-xs text-slate-500 mt-1">Computer Science Major</p>
            </div>
        </div>

        <!-- Academic & Emergency details -->
        <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 md:col-span-2 space-y-6">
            <div>
                <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-3 border-b pb-1">Campus Details</h3>
                <div class="grid grid-cols-2 gap-4 text-xs">
                    <div>
                        <span class="text-slate-400">Department</span>
                        <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Computer Science & Engineering</p>
                    </div>
                    <div>
                        <span class="text-slate-400">Current Year</span>
                        <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">3rd Year (Semester 6)</p>
                    </div>
                    <div>
                        <span class="text-slate-400">Dormitory Block</span>
                        <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Lincoln Halls, Room 302</p>
                    </div>
                    <div>
                        <span class="text-slate-400">Campus Card ID</span>
                        <p class="font-mono font-bold text-slate-800 dark:text-slate-200 mt-0.5">CC-4489320</p>
                    </div>
                </div>
            </div>

            <div>
                <h3 class="font-bold text-sm uppercase tracking-wider text-red-400 mb-3 border-b pb-1">Critical Medical Details (For Emergency Responders)</h3>
                <div class="grid grid-cols-2 gap-4 text-xs">
                    <div>
                        <span class="text-slate-400">Blood Type</span>
                        <p class="font-bold text-red-500 mt-0.5">O-Positive (O+)</p>
                    </div>
                    <div>
                        <span class="text-slate-400">Allergies</span>
                        <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Penicillin, Peanuts</p>
                    </div>
                    <div>
                        <span class="text-slate-400">Chronic Illnesses</span>
                        <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">Mild Asthma (Inhaler in backpack)</p>
                    </div>
                    <div>
                        <span class="text-slate-400">Health Insurance</span>
                        <p class="font-bold text-slate-800 dark:text-slate-200 mt-0.5">BlueShield Student Health (#BS-9023)</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write profile.html
with open('templates/student/profile.html', 'w', encoding='utf-8') as f:
    f.write(profile_html)

# ----------------- STUDENT: SETTINGS -----------------
settings_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Student Settings{% endblock %}
{% block content %}
<div class="max-w-3xl mx-auto py-6 space-y-6">
    <div class="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Settings & Preferences</h1>
            <p class="text-xs text-slate-400">Configure theme, emergency notifications, and private logs.</p>
        </div>
        <i data-lucide="settings" class="w-6 h-6 text-blue-500"></i>
    </div>

    <div class="glass rounded-3xl p-6 border border-white/20 dark:border-slate-800/80 space-y-6">
        <!-- Notification Settings -->
        <div>
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-4 flex items-center gap-2">
                <i data-lucide="bell" class="w-4 h-4"></i> Notification Channels
            </h3>
            
            <div class="space-y-4 text-xs">
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Instant SMS Emergency Alerts</p>
                        <p class="text-slate-400">Send SMS warnings on SOS triggers near your current block.</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-600">
                </div>
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Email Digest & Advisories</p>
                        <p class="text-slate-400">Receive weather alerts and maintenance schedules weekly.</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-600">
                </div>
                <div class="flex justify-between items-center">
                    <div>
                        <p class="font-bold">Continuous Location Streaming</p>
                        <p class="text-slate-400">Automatically stream coordinates during active SOS alerts.</p>
                    </div>
                    <input type="checkbox" checked class="w-4 h-4 accent-blue-600">
                </div>
            </div>
        </div>

        <hr class="border-slate-200 dark:border-slate-800">

        <!-- Theme Preferences -->
        <div>
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 mb-4 flex items-center gap-2">
                <i data-lucide="palette" class="w-4 h-4"></i> Display Preferences
            </h3>
            <div class="flex gap-4">
                <button onclick="setThemeDirect('dark')" class="flex-1 p-4 rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-900 text-white flex flex-col items-center justify-center font-bold text-xs gap-2">
                    <i data-lucide="moon" class="w-5 h-5 text-indigo-400"></i>
                    Dark Mode
                </button>
                <button onclick="setThemeDirect('light')" class="flex-1 p-4 rounded-xl border border-slate-200 dark:border-slate-800 bg-white text-slate-900 flex flex-col items-center justify-center font-bold text-xs gap-2">
                    <i data-lucide="sun" class="w-5 h-5 text-amber-500"></i>
                    Light Mode
                </button>
            </div>
        </div>

        <!-- Danger Area -->
        <hr class="border-slate-200 dark:border-slate-800">
        <div>
            <h3 class="font-bold text-sm uppercase tracking-wider text-red-500 mb-4 flex items-center gap-2">
                <i data-lucide="alert-triangle" class="w-4 h-4"></i> Danger Zone
            </h3>
            <button onclick="deleteAccount()" class="px-5 py-3 border border-red-500/30 hover:bg-red-500/10 text-red-500 font-bold rounded-xl text-xs transition-all">
                Deactivate ShieldCampus Account
            </button>
        </div>
    </div>
</div>

<script>
    function setThemeDirect(theme) {
        if (theme === 'dark') {
            document.documentElement.classList.add('dark');
            localStorage.theme = 'dark';
        } else {
            document.documentElement.classList.remove('dark');
            localStorage.theme = 'light';
        }
        showToast(`Switched to ${theme.toUpperCase()} theme.`, 'success');
    }

    function deleteAccount() {
        const conf = confirm("Are you sure you want to deactivate your campus safety account?");
        if(conf) {
            showToast("Account deactivation requested.", "danger");
        }
    }
</script>
{% endblock %}
"""

# Write settings.html
with open('templates/student/settings.html', 'w', encoding='utf-8') as f:
    f.write(settings_html)

print("Remaining student templates generated successfully.")
