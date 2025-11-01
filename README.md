# 📱 Phone Number Tracker

A comprehensive web-based phone number tracking application that allows you to monitor and manage phone number information, activity logs, and statistics.

## Features

### Core Functionality
- **Add Phone Numbers**: Track phone numbers with owner information, location, and notes
- **Activity Tracking**: Log call and SMS activities for each tracked number
- **Statistics Dashboard**: View real-time statistics including:
  - Total tracked numbers
  - Total calls logged
  - Total SMS logged
  - Unique locations
- **Detailed View**: View comprehensive details for each tracked phone number
- **Activity Log**: Monitor all tracking activities with timestamps
- **Data Export**: Export all tracking data as JSON
- **Data Persistence**: All data is stored locally using browser localStorage

### User Interface
- Modern, responsive design that works on desktop and mobile
- Beautiful gradient color scheme
- Smooth animations and transitions
- Modal dialogs for detailed information
- Real-time statistics updates

## How to Use

### Getting Started
1. Open `index.html` in your web browser
2. The application will load with an empty tracking list

### Adding a Phone Number
1. Fill in the form at the top:
   - **Phone Number**: Enter the phone number (e.g., +1 (555) 123-4567)
   - **Owner Name**: Enter the name of the phone owner
   - **Location**: Enter the location (optional)
   - **Notes**: Add any additional information (optional)
2. Click "Add to Tracker"
3. The phone number will appear in the tracked list below

### Tracking Activities
For each tracked phone number, you can:
- **View Details**: Click "Details" to see comprehensive information
- **Log Call**: Click the 📞 Call button to log a call activity
- **Log SMS**: Click the 💬 SMS button to log an SMS activity
- **Delete**: Remove the phone number from tracking

### Viewing Statistics
The statistics cards at the top show:
- Total number of tracked phones
- Total calls logged across all numbers
- Total SMS logged across all numbers
- Number of unique locations

### Activity Log
The activity log section shows recent activities including:
- Phone numbers added or removed
- Call activities logged
- SMS activities logged
- Data exports

### Exporting Data
1. Click the "📥 Export Data" button
2. A JSON file will be downloaded containing all tracked numbers and activity logs
3. The file is named with a timestamp for easy organization

### Clearing Data
1. Click the "🗑️ Clear All" button
2. Confirm the action
3. All tracking data will be permanently deleted

## Technical Details

### Technologies Used
- **HTML5**: Structure and semantic markup
- **CSS3**: Styling with modern features (Grid, Flexbox, Animations)
- **JavaScript (ES6+)**: Application logic and data management
- **LocalStorage API**: Client-side data persistence

### File Structure
```
/vercel/sandbox/
├── index.html      # Main HTML structure
├── styles.css      # All styling and responsive design
├── script.js       # Application logic and functionality
└── README.md       # This file
```

### Data Storage
All data is stored in the browser's localStorage:
- **trackedNumbers**: Array of tracked phone number objects
- **activityLog**: Array of activity log entries

### Data Structure

#### Tracked Phone Number Object
```javascript
{
    id: 1234567890,              // Unique timestamp ID
    phoneNumber: "+1 555-1234",  // Phone number
    ownerName: "John Doe",       // Owner name
    location: "New York, USA",   // Location
    notes: "Additional info",    // Notes
    addedDate: "2025-11-01...",  // ISO date string
    lastActivity: "2025-11-01...", // ISO date string
    callCount: 5,                // Number of calls
    smsCount: 10,                // Number of SMS
    status: "Active"             // Status
}
```

#### Activity Log Object
```javascript
{
    id: 1234567890,              // Unique timestamp ID
    icon: "📱",                  // Emoji icon
    title: "Phone Added",        // Activity title
    description: "Added...",     // Activity description
    timestamp: "2025-11-01..."   // ISO date string
}
```

## Browser Compatibility
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Opera (latest)

## Privacy & Security
- All data is stored locally in your browser
- No data is sent to any external servers
- Data persists until you clear it or clear browser data
- Export feature allows you to backup your data

## Limitations
- Data is stored in browser localStorage (typically 5-10MB limit)
- Data is not synchronized across devices
- Clearing browser data will delete all tracking information
- This is a demonstration/educational tool - not for actual phone tracking

## Future Enhancements
Possible features for future versions:
- Import data from JSON files
- Search and filter functionality
- Charts and graphs for statistics
- Dark mode toggle
- Cloud synchronization
- Multi-user support
- Advanced analytics

## License
This is a demonstration project. Feel free to use and modify as needed.

## Disclaimer
This application is for educational and demonstration purposes only. It does not actually track phone numbers or access any real phone data. All tracking activities are simulated and stored locally in your browser.
