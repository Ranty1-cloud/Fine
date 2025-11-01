// Phone Tracker Application
class PhoneTracker {
    constructor() {
        this.trackedNumbers = this.loadData('trackedNumbers') || [];
        this.activityLog = this.loadData('activityLog') || [];
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.render();
        this.updateStats();
    }

    setupEventListeners() {
        const form = document.getElementById('addPhoneForm');
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            this.addPhoneNumber();
        });
    }

    addPhoneNumber() {
        const phoneNumber = document.getElementById('phoneNumber').value;
        const ownerName = document.getElementById('ownerName').value;
        const location = document.getElementById('location').value;
        const notes = document.getElementById('notes').value;

        const phoneData = {
            id: Date.now(),
            phoneNumber: phoneNumber,
            ownerName: ownerName,
            location: location || 'Unknown',
            notes: notes,
            addedDate: new Date().toISOString(),
            lastActivity: new Date().toISOString(),
            callCount: 0,
            smsCount: 0,
            status: 'Active'
        };

        this.trackedNumbers.push(phoneData);
        this.saveData('trackedNumbers', this.trackedNumbers);

        this.addActivity('📱', 'Phone Added', `Added ${ownerName} (${phoneNumber}) to tracking`);

        document.getElementById('addPhoneForm').reset();
        this.render();
        this.updateStats();

        this.showNotification('Phone number added successfully!');
    }

    deletePhone(id) {
        if (confirm('Are you sure you want to remove this phone number from tracking?')) {
            const phone = this.trackedNumbers.find(p => p.id === id);
            this.trackedNumbers = this.trackedNumbers.filter(p => p.id !== id);
            this.saveData('trackedNumbers', this.trackedNumbers);

            this.addActivity('🗑️', 'Phone Removed', `Removed ${phone.ownerName} (${phone.phoneNumber}) from tracking`);

            this.render();
            this.updateStats();
            this.showNotification('Phone number removed from tracking');
        }
    }

    simulateCall(id) {
        const phone = this.trackedNumbers.find(p => p.id === id);
        if (phone) {
            phone.callCount++;
            phone.lastActivity = new Date().toISOString();
            this.saveData('trackedNumbers', this.trackedNumbers);

            this.addActivity('📞', 'Call Detected', `Call activity on ${phone.ownerName} (${phone.phoneNumber})`);

            this.render();
            this.updateStats();
            this.showNotification('Call activity logged');
        }
    }

    simulateSMS(id) {
        const phone = this.trackedNumbers.find(p => p.id === id);
        if (phone) {
            phone.smsCount++;
            phone.lastActivity = new Date().toISOString();
            this.saveData('trackedNumbers', this.trackedNumbers);

            this.addActivity('💬', 'SMS Detected', `SMS activity on ${phone.ownerName} (${phone.phoneNumber})`);

            this.render();
            this.updateStats();
            this.showNotification('SMS activity logged');
        }
    }

    showDetails(id) {
        const phone = this.trackedNumbers.find(p => p.id === id);
        if (!phone) return;

        const modalBody = document.getElementById('modalBody');
        modalBody.innerHTML = `
            <div class="detail-section">
                <h3>Basic Information</h3>
                <div class="detail-row">
                    <span class="detail-label">Phone Number:</span>
                    <span class="detail-value">${phone.phoneNumber}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Owner Name:</span>
                    <span class="detail-value">${phone.ownerName}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Location:</span>
                    <span class="detail-value">${phone.location}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Status:</span>
                    <span class="detail-value">${phone.status}</span>
                </div>
            </div>

            <div class="detail-section">
                <h3>Activity Statistics</h3>
                <div class="detail-row">
                    <span class="detail-label">Total Calls:</span>
                    <span class="detail-value">${phone.callCount}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Total SMS:</span>
                    <span class="detail-value">${phone.smsCount}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Added Date:</span>
                    <span class="detail-value">${this.formatDate(phone.addedDate)}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Last Activity:</span>
                    <span class="detail-value">${this.formatDate(phone.lastActivity)}</span>
                </div>
            </div>

            ${phone.notes ? `
            <div class="detail-section">
                <h3>Notes</h3>
                <p>${phone.notes}</p>
            </div>
            ` : ''}

            <div class="detail-section">
                <h3>Quick Actions</h3>
                <div style="display: flex; gap: 10px; margin-top: 10px;">
                    <button class="btn btn-success" onclick="tracker.simulateCall(${phone.id}); closeModal();">Log Call</button>
                    <button class="btn btn-success" onclick="tracker.simulateSMS(${phone.id}); closeModal();">Log SMS</button>
                </div>
            </div>
        `;

        document.getElementById('detailsModal').style.display = 'block';
    }

    addActivity(icon, title, description) {
        const activity = {
            id: Date.now(),
            icon: icon,
            title: title,
            description: description,
            timestamp: new Date().toISOString()
        };

        this.activityLog.unshift(activity);
        
        // Keep only last 50 activities
        if (this.activityLog.length > 50) {
            this.activityLog = this.activityLog.slice(0, 50);
        }

        this.saveData('activityLog', this.activityLog);
        this.renderActivityLog();
    }

    render() {
        const trackedList = document.getElementById('trackedList');

        if (this.trackedNumbers.length === 0) {
            trackedList.innerHTML = '<p class="empty-state">No phone numbers tracked yet. Add one above to get started.</p>';
            return;
        }

        trackedList.innerHTML = this.trackedNumbers.map(phone => `
            <div class="tracked-item">
                <div class="tracked-header">
                    <div class="tracked-info">
                        <h3>${phone.ownerName}</h3>
                        <p>${phone.phoneNumber}</p>
                    </div>
                    <div class="tracked-actions">
                        <button class="btn-small btn-info" onclick="tracker.showDetails(${phone.id})">Details</button>
                        <button class="btn-small btn-success" onclick="tracker.simulateCall(${phone.id})">📞 Call</button>
                        <button class="btn-small btn-success" onclick="tracker.simulateSMS(${phone.id})">💬 SMS</button>
                        <button class="btn-small btn-danger" onclick="tracker.deletePhone(${phone.id})">Delete</button>
                    </div>
                </div>
                <div class="tracked-meta">
                    <span class="meta-item">📍 ${phone.location}</span>
                    <span class="meta-item">📞 ${phone.callCount} calls</span>
                    <span class="meta-item">💬 ${phone.smsCount} SMS</span>
                    <span class="meta-item">🕒 Last: ${this.formatDate(phone.lastActivity)}</span>
                </div>
                ${phone.notes ? `<p style="margin-top: 10px; color: #666; font-size: 0.9rem;">📝 ${phone.notes}</p>` : ''}
            </div>
        `).join('');
    }

    renderActivityLog() {
        const activityLog = document.getElementById('activityLog');

        if (this.activityLog.length === 0) {
            activityLog.innerHTML = '<p class="empty-state">No activity recorded yet.</p>';
            return;
        }

        activityLog.innerHTML = this.activityLog.slice(0, 20).map(activity => `
            <div class="activity-item">
                <div class="activity-icon">${activity.icon}</div>
                <div class="activity-content">
                    <h4>${activity.title}</h4>
                    <p>${activity.description}</p>
                </div>
                <div class="activity-time">${this.formatDate(activity.timestamp)}</div>
            </div>
        `).join('');
    }

    updateStats() {
        const totalTracked = this.trackedNumbers.length;
        const totalCalls = this.trackedNumbers.reduce((sum, phone) => sum + phone.callCount, 0);
        const totalSMS = this.trackedNumbers.reduce((sum, phone) => sum + phone.smsCount, 0);
        const uniqueLocations = new Set(this.trackedNumbers.map(phone => phone.location)).size;

        document.getElementById('totalTracked').textContent = totalTracked;
        document.getElementById('totalCalls').textContent = totalCalls;
        document.getElementById('totalSMS').textContent = totalSMS;
        document.getElementById('uniqueLocations').textContent = uniqueLocations;
    }

    formatDate(dateString) {
        const date = new Date(dateString);
        const now = new Date();
        const diffMs = now - date;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMs / 3600000);
        const diffDays = Math.floor(diffMs / 86400000);

        if (diffMins < 1) return 'Just now';
        if (diffMins < 60) return `${diffMins}m ago`;
        if (diffHours < 24) return `${diffHours}h ago`;
        if (diffDays < 7) return `${diffDays}d ago`;

        return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }

    showNotification(message) {
        // Simple notification - could be enhanced with a toast library
        alert(message);
    }

    saveData(key, data) {
        localStorage.setItem(key, JSON.stringify(data));
    }

    loadData(key) {
        const data = localStorage.getItem(key);
        return data ? JSON.parse(data) : null;
    }
}

// Global functions
function exportData() {
    const tracker = window.tracker;
    const data = {
        trackedNumbers: tracker.trackedNumbers,
        activityLog: tracker.activityLog,
        exportDate: new Date().toISOString()
    };

    const dataStr = JSON.stringify(data, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `phone-tracker-export-${Date.now()}.json`;
    link.click();
    URL.revokeObjectURL(url);

    tracker.addActivity('📥', 'Data Exported', 'Tracking data exported successfully');
    tracker.showNotification('Data exported successfully!');
}

function clearAllData() {
    if (confirm('Are you sure you want to clear all tracking data? This action cannot be undone.')) {
        localStorage.clear();
        location.reload();
    }
}

function closeModal() {
    document.getElementById('detailsModal').style.display = 'none';
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('detailsModal');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
}

// Initialize the tracker
const tracker = new PhoneTracker();
window.tracker = tracker;
