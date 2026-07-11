import os

os.makedirs('templates/admin_panel', exist_ok=True)

# ----------------- ADMIN: DASHBOARD -----------------
dashboard_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Admin Dashboard{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="glass p-6 rounded-3xl border border-white/20 dark:border-slate-800/80 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
            <h1 class="text-2xl md:text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">System Admin Controls</h1>
            <p class="text-xs text-slate-400 mt-1">Supervise campus security units, database directories, jobs, and emergency response statistics.</p>
        </div>
        <div class="flex gap-2">
            <span class="px-3.5 py-1.5 bg-blue-500/10 border border-blue-500/20 text-blue-500 rounded-xl text-xs font-bold flex items-center gap-1.5"><i data-lucide="shield-check" class="w-4 h-4"></i> System Status: NORMAL</span>
        </div>
    </div>

    <!-- Admin stats overview -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-blue-500/10 text-blue-500 flex items-center justify-center">
                <i data-lucide="users" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Total Students</p>
                <p class="text-xl font-bold text-slate-800 dark:text-white">4,820 Students</p>
            </div>
        </div>
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-500/10 text-indigo-500 flex items-center justify-center">
                <i data-lucide="shield" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Security Staff</p>
                <p class="text-xl font-bold text-slate-800 dark:text-white">18 Guards Active</p>
            </div>
        </div>
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-red-500/10 text-red-500 flex items-center justify-center">
                <i data-lucide="alert-octagon" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Active Emergencies</p>
                <p class="text-xl font-bold text-red-500">1 SOS Dispatch</p>
            </div>
        </div>
        <div class="glass p-5 rounded-2xl border border-white/20 dark:border-slate-800/80 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-amber-500/10 text-amber-500 flex items-center justify-center">
                <i data-lucide="file-warning" class="w-6 h-6"></i>
            </div>
            <div>
                <p class="text-xs text-slate-400 font-semibold uppercase tracking-wider">Pending Reports</p>
                <p class="text-xl font-bold text-slate-800 dark:text-white">3 Incidents</p>
            </div>
        </div>
    </div>

    <!-- Active Management Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Quick Administrative Shortcuts -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 space-y-4">
            <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400 flex items-center gap-2"><i data-lucide="lock" class="w-4 h-4 text-blue-500"></i> Admin Management Gateway</h3>
            <div class="grid grid-cols-1 gap-2 pt-2 text-xs">
                <a href="/admin-panel/users/" class="flex items-center gap-3 p-3 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/45 dark:border-slate-800/45">
                    <i data-lucide="users" class="w-4 h-4 text-blue-500"></i> Users Directory & CRUD
                </a>
                <a href="/admin-panel/careers/" class="flex items-center gap-3 p-3 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/45 dark:border-slate-800/45">
                    <i data-lucide="briefcase" class="w-4 h-4 text-indigo-500"></i> Career Postings & Placements
                </a>
                <a href="/admin-panel/scholarships/" class="flex items-center gap-3 p-3 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/45 dark:border-slate-800/45">
                    <i data-lucide="award" class="w-4 h-4 text-amber-500"></i> Scholarship Allocations
                </a>
                <a href="/admin-panel/reports/" class="flex items-center gap-3 p-3 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800/50 dark:hover:bg-slate-800/80 rounded-xl transition-all border border-slate-200/45 dark:border-slate-800/45">
                    <i data-lucide="download" class="w-4 h-4 text-emerald-500"></i> Export Audit PDF/Excel Logs
                </a>
            </div>
        </div>

        <!-- Latest Incidents -->
        <div class="glass p-5 rounded-3xl border border-white/20 dark:border-slate-800/80 lg:col-span-2 space-y-4">
            <div class="flex justify-between items-center pb-2 border-b border-slate-200/50 dark:border-slate-800/50">
                <h3 class="font-bold text-sm uppercase tracking-wider text-slate-400">Recent Incident Records</h3>
                <a href="/admin-panel/incidents/" class="text-xs text-blue-500 hover:underline font-semibold">View Logs</a>
            </div>
            
            <div class="space-y-3 text-xs">
                <div class="p-3 bg-slate-100/50 dark:bg-slate-900/40 border border-slate-200/40 dark:border-slate-800/40 rounded-xl flex justify-between items-center">
                    <div>
                        <p class="font-bold">Sparks near Chemical Gas Line</p>
                        <p class="text-[10px] text-slate-400">Engineering Annex corridor</p>
                    </div>
                    <span class="px-2 py-0.5 bg-red-500/10 text-red-500 font-bold rounded">HIGH RISK</span>
                </div>
                <div class="p-3 bg-slate-100/50 dark:bg-slate-900/40 border border-slate-200/40 dark:border-slate-800/40 rounded-xl flex justify-between items-center">
                    <div>
                        <p class="font-bold">Student lost ID card at cafeteria</p>
                        <p class="text-[10px] text-slate-400">Food Court entrance</p>
                    </div>
                    <span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 font-bold rounded">RESOLVED</span>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# Write dashboard.html
with open('templates/admin_panel/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(dashboard_html)

# ----------------- ADMIN: USERS CRUD -----------------
users_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Users Directory{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">System Users Directory</h1>
            <p class="text-xs text-slate-400">Lookup parents, students, administrators and safety patrol guards.</p>
        </div>
        <button onclick="openCreateUserModal()" class="px-4 py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-bold flex items-center gap-1.5 shadow-lg shadow-blue-500/15">
            <i data-lucide="user-plus" class="w-4 h-4"></i> Add User
        </button>
    </div>

    <!-- Users Table -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
                <thead>
                    <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase tracking-wider">
                        <th class="p-4">Name</th>
                        <th class="p-4">Email</th>
                        <th class="p-4">Role Group</th>
                        <th class="p-4">Details</th>
                        <th class="p-4 text-right">Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 dark:divide-slate-850" id="users-tbody">
                    <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                        <td class="p-4 font-bold">Alex Carter</td>
                        <td class="p-4">alex.carter@campus.edu</td>
                        <td class="p-4"><span class="px-2.5 py-0.5 bg-blue-500/10 text-blue-500 border border-blue-500/20 rounded font-bold uppercase">Student</span></td>
                        <td class="p-4 text-slate-400">CS 3rd Year | Lincoln Room 302</td>
                        <td class="p-4 text-right flex justify-end gap-2">
                            <button onclick="editUser(this)" class="p-1.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-300 rounded-lg"><i data-lucide="edit-2" class="w-3.5 h-3.5"></i></button>
                            <button onclick="deleteUser(this)" class="p-1.5 bg-red-500/10 hover:bg-red-500/20 text-red-500 rounded-lg"><i data-lucide="trash-2" class="w-3.5 h-3.5"></i></button>
                        </td>
                    </tr>
                    <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                        <td class="p-4 font-bold">Marcus Vance</td>
                        <td class="p-4">marcus.vance@campus.edu</td>
                        <td class="p-4"><span class="px-2.5 py-0.5 bg-indigo-500/10 text-indigo-500 border border-indigo-500/20 rounded font-bold uppercase">Security</span></td>
                        <td class="p-4 text-slate-400">Captain | Zone Alpha</td>
                        <td class="p-4 text-right flex justify-end gap-2">
                            <button onclick="editUser(this)" class="p-1.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-300 rounded-lg"><i data-lucide="edit-2" class="w-3.5 h-3.5"></i></button>
                            <button onclick="deleteUser(this)" class="p-1.5 bg-red-500/10 hover:bg-red-500/20 text-red-500 rounded-lg"><i data-lucide="trash-2" class="w-3.5 h-3.5"></i></button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>

<!-- Create User Modal -->
<div id="create-user-modal" class="hidden fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4">
    <div class="glass w-full max-w-md rounded-3xl p-6 shadow-2xl border border-white/20 dark:border-slate-800/80 space-y-4">
        <h3 class="font-bold text-lg">Add New System User</h3>
        <div class="space-y-3">
            <div>
                <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Full Name</label>
                <input type="text" id="add-uname" class="w-full px-4 py-2.5 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm" placeholder="e.g. John Doe">
            </div>
            <div>
                <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Email Address</label>
                <input type="email" id="add-uemail" class="w-full px-4 py-2.5 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm" placeholder="e.g. john@campus.edu">
            </div>
            <div>
                <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-400 mb-1">Role Group</label>
                <select id="add-urole" class="w-full px-4 py-2.5 rounded-xl bg-white/40 dark:bg-slate-900/40 border border-slate-200 dark:border-slate-800 outline-none text-sm">
                    <option value="Student">Student</option>
                    <option value="Security">Security Staff</option>
                    <option value="Parent">Parent / Guardian</option>
                    <option value="Admin">Administrator</option>
                </select>
            </div>
        </div>
        <div class="flex gap-2 pt-2">
            <button onclick="closeCreateUserModal()" class="flex-1 py-2.5 rounded-xl bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 font-bold text-xs">Cancel</button>
            <button onclick="saveNewUser()" class="flex-1 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-bold text-xs">Add User</button>
        </div>
    </div>
</div>

<script>
    function openCreateUserModal() {
        document.getElementById('create-user-modal').classList.remove('hidden');
    }
    function closeCreateUserModal() {
        document.getElementById('create-user-modal').classList.add('hidden');
    }
    function saveNewUser() {
        const name = document.getElementById('add-uname').value;
        const email = document.getElementById('add-uemail').value;
        const role = document.getElementById('add-urole').value;

        if(!name || !email) {
            showToast("Fill in name and email details", "warning");
            return;
        }

        const tbody = document.getElementById('users-tbody');
        const row = document.createElement('tr');
        row.className = "hover:bg-slate-100/30 dark:hover:bg-slate-800/20";
        row.innerHTML = `
            <td class="p-4 font-bold">${name}</td>
            <td class="p-4">${email}</td>
            <td class="p-4"><span class="px-2.5 py-0.5 bg-blue-500/10 text-blue-500 border border-blue-500/20 rounded font-bold uppercase">${role}</span></td>
            <td class="p-4 text-slate-400">Custom user addition</td>
            <td class="p-4 text-right flex justify-end gap-2">
                <button onclick="editUser(this)" class="p-1.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-300 rounded-lg"><i data-lucide="edit-2" class="w-3.5 h-3.5"></i></button>
                <button onclick="deleteUser(this)" class="p-1.5 bg-red-500/10 hover:bg-red-500/20 text-red-500 rounded-lg"><i data-lucide="trash-2" class="w-3.5 h-3.5"></i></button>
            </td>
        `;
        tbody.appendChild(row);
        lucide.createIcons();
        closeCreateUserModal();
        showToast("New user successfully registered.", "success");
    }

    function deleteUser(btn) {
        btn.closest('tr').remove();
        showToast("User record deleted.", "danger");
    }

    function editUser() {
        showToast("User edit modal opening...", "info");
    }
</script>
{% endblock %}
"""

# Write users.html
with open('templates/admin_panel/users.html', 'w', encoding='utf-8') as f:
    f.write(users_html)

# ----------------- ADMIN: STUDENTS LIST -----------------
students_html = """{% extends "base.html" %}
{% block title %}ShieldCampus | Students List{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
            <h1 class="text-2xl font-extrabold text-slate-900 dark:text-white">Active Student Roster</h1>
            <p class="text-xs text-slate-400">Total registered students catalog lookup.</p>
        </div>
        <i data-lucide="graduation-cap" class="w-6 h-6 text-blue-500"></i>
    </div>

    <!-- Students Directory list -->
    <div class="glass rounded-3xl border border-white/20 dark:border-slate-800/80 overflow-hidden">
        <table class="w-full text-left text-xs border-collapse">
            <thead>
                <tr class="bg-slate-100 dark:bg-slate-900/40 border-b border-slate-200 dark:border-slate-800 text-slate-400 font-bold uppercase">
                    <th class="p-4">Name</th>
                    <th class="p-4">Roll</th>
                    <th class="p-4">Department</th>
                    <th class="p-4">Contact</th>
                    <th class="p-4">Med Warnings</th>
                    <th class="p-4 text-right font-bold">Options</th>
                </tr>
            </thead>
            <tbody>
                <tr class="hover:bg-slate-100/30 dark:hover:bg-slate-800/20">
                    <td class="p-4 font-bold">Alex Carter</td>
                    <td class="p-4">#2026CS88</td>
                    <td class="p-4">Computer Science</td>
                    <td class="p-4 font-mono">+1 (555) 123-4567</td>
                    <td class="p-4 text-amber-500 font-medium">Asthma</td>
                    <td class="p-4 text-right">
                        <button onclick="showToast('Locking student account...', 'warning')" class="text-xs text-red-500 hover:underline">Flag Account</button>
                    </td>
                </tr>
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
"""

# Write students.html
with open('templates/admin_panel/students.html', 'w', encoding='utf-8') as f:
    f.write(students_html)

print("Created admin dashboard, users, and students templates.")
