document.addEventListener('DOMContentLoaded', () => {
    fetchUsers();

    document.getElementById('addUserForm').addEventListener('submit', async (e) => {
        e.preventDefault();

        const data = {
            name: document.getElementById('name').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value,
            course: document.getElementById('course').value,
            year: document.getElementById('year').value,
            role: document.getElementById('role').value
        };

        try {
            const response = await fetch('/api/users', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            if (response.ok) {
                document.getElementById('addUserForm').reset();
                fetchUsers();
            } else {
                alert('Failed to register student');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred');
        }
    });
});

async function fetchUsers() {
    try {
        const response = await fetch('/api/users');
        const users = await response.json();
        renderUsers(users);
    } catch (error) {
        console.error('Error fetching students:', error);
    }
}

function renderUsers(users) {
    const tbody = document.getElementById('usersTableBody');
    const countSpan = document.getElementById('userCount');
    const emptyState = document.getElementById('emptyState');

    tbody.innerHTML = '';
    countSpan.textContent = `${users.length} Student${users.length !== 1 ? 's' : ''}`;

    if (users.length === 0) {
        emptyState.classList.remove('hidden');
    } else {
        emptyState.classList.add('hidden');
        users.forEach(user => {
            const tr = document.createElement('tr');
            tr.className = 'hover:bg-gray-50 transition-colors';
            tr.innerHTML = `
                <td class="px-6 py-4 whitespace-nowrap">
                    <div class="text-sm font-medium text-gray-900">${user.name || '-'}</div>
                    <div class="text-xs text-gray-500">ID: ${user.id ? user.id.substring(0, 8) : '...'}...</div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                    <div class="text-sm text-gray-900">${user.email || '-'}</div>
                    <div class="text-xs text-gray-500">${user.phone || '-'}</div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                    <div class="text-sm text-gray-900">${user.course || '-'}</div>
                    <div class="text-xs text-gray-500">${user.year || '-'}</div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                    <span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                        ${user.role || 'Active'}
                    </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                    <button onclick='openEditModal(${JSON.stringify(user).replace(/'/g, "&#39;")})' class="text-indigo-600 hover:text-indigo-900 mr-4 transition-colors">Edit</button>
                    <button onclick="deleteUser('${user.id}')" class="text-red-600 hover:text-red-900 transition-colors">Delete</button>
                </td>
            `;
            tbody.appendChild(tr);
        });
    }
}

async function deleteUser(id) {
    if (!confirm('Are you sure you want to remove this student record?')) return;

    try {
        const response = await fetch(`/api/users/${id}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            fetchUsers();
        } else {
            alert('Failed to delete student');
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

function openEditModal(user) {
    document.getElementById('editUserId').value = user.id;
    document.getElementById('editName').value = user.name || '';
    document.getElementById('editEmail').value = user.email || '';
    document.getElementById('editPhone').value = user.phone || '';
    document.getElementById('editCourse').value = user.course || '';
    document.getElementById('editYear').value = user.year || '1st Year';
    document.getElementById('editRole').value = user.role || 'Active';

    document.getElementById('editModal').classList.remove('hidden');
}

function closeModal() {
    document.getElementById('editModal').classList.add('hidden');
}

async function submitEdit() {
    const id = document.getElementById('editUserId').value;
    const data = {
        name: document.getElementById('editName').value,
        email: document.getElementById('editEmail').value,
        phone: document.getElementById('editPhone').value,
        course: document.getElementById('editCourse').value,
        year: document.getElementById('editYear').value,
        role: document.getElementById('editRole').value
    };

    try {
        const response = await fetch(`/api/users/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            closeModal();
            fetchUsers();
        } else {
            alert('Failed to update student details');
        }
    } catch (error) {
        console.error('Error:', error);
    }
}
