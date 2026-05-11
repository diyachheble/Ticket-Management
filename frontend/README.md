# Frontend - GitHub Ticket Automation System

Modern React.js + Tailwind CSS dashboard for uploading Excel files and managing automated GitHub ticket creation.

## 📋 Overview

This frontend application provides:
- Drag-and-drop Excel file upload
- Real-time ticket preview
- Creation progress tracking
- Comprehensive logging and error display
- Responsive modern UI
- Dry-run mode for testing

## 🏗️ Architecture

### Directory Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── UI.jsx               # Reusable UI components
│   │   ├── FileUpload.jsx       # File upload component
│   │   ├── TicketDisplay.jsx    # Ticket table & results
│   │   └── Logs.jsx             # Logs panel component
│   │
│   ├── pages/
│   │   └── Dashboard.jsx        # Main dashboard page
│   │
│   ├── services/
│   │   ├── apiClient.js         # Axios client setup
│   │   └── ticketAPI.js         # API methods
│   │
│   ├── hooks/
│   │   └── useTickets.js        # Custom React hooks
│   │
│   ├── utils/
│   │   ├── helpers.js           # Formatting utilities
│   │   └── fileHandlers.js      # File utilities
│   │
│   ├── App.jsx                  # Main App component
│   ├── App.css
│   ├── main.jsx                 # React entry point
│   └── index.css                # Global styles
│
├── index.html                   # HTML template
├── package.json                 # Dependencies
├── vite.config.js               # Vite configuration
├── tailwind.config.js           # Tailwind configuration
├── postcss.config.js            # PostCSS configuration
├── .env                         # Environment variables
├── .env.example                 # Example .env
└── .gitignore
```

## 🚀 Installation & Setup

### 1. Prerequisites
```bash
node --version     # v16+ recommended
npm --version      # v7+
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env if needed (default works for localhost)
```

### 4. Run Development Server
```bash
npm run dev
```

Application opens at `http://localhost:3000`

### 5. Build for Production
```bash
npm run build
```

Output in `dist/` directory

## 📊 Component Documentation

### UI Components

#### Navbar
Global navigation bar with project branding
```jsx
<Navbar />
```

#### Card
Reusable container component
```jsx
<Card className="custom-class">
  Content here
</Card>
```

#### Button
Flexible button component
```jsx
<Button 
  variant="primary"    // primary, secondary, success, danger
  size="md"            // sm, md, lg
  disabled={false}
  onClick={handleClick}
>
  Click me
</Button>
```

#### Badge
Status/label badge
```jsx
<Badge variant="blue">Label</Badge>  // blue, green, red, yellow, gray
```

#### ProgressBar
Progress indicator
```jsx
<ProgressBar progress={75} label="Upload Progress" />
```

#### Alert
Alert/notification box
```jsx
<Alert 
  type="success"      // success, error, warning, info
  title="Done!"
  message="Operation completed"
  onClose={handleClose}
/>
```

#### LoadingSpinner
Animated loading indicator
```jsx
<LoadingSpinner size="md" />  // sm, md, lg
```

### Feature Components

#### FileUpload
Drag-and-drop file upload
```jsx
<FileUpload 
  onFileSelect={handleFileSelect}
  loading={false}
/>
```

#### TicketTable
Display parsed tickets in table
```jsx
<TicketTable 
  tickets={tickets}
  loading={false}
  preview={true}  // Show first 10 only
/>
```

#### CreationResults
Show ticket creation results
```jsx
<CreationResults 
  results={creationResults}
  loading={false}
/>
```

#### LogsPanel
Display operation logs
```jsx
<LogsPanel 
  logs={logs}
  resultSummary={summary}
/>
```

## 🎣 Custom Hooks

### useFileUpload
Manage file upload state
```jsx
const { uploading, uploadProgress, uploadFile } = useFileUpload();

const handleUpload = async (file) => {
  const result = await uploadFile(file);
};
```

### useTicketCreation
Manage ticket creation state
```jsx
const { creating, progress, creationResults, createTickets } = useTicketCreation();

const handleCreate = async (tickets) => {
  const result = await createTickets(tickets, dryRun);
};
```

### useProjectFields
Fetch and manage project fields
```jsx
const { fields, loading, error, fetchFields } = useProjectFields();

useEffect(() => {
  fetchFields();
}, []);
```

## 🔌 API Integration

### API Client Setup

```javascript
// src/services/apiClient.js
import apiClient from './apiClient';

// Auto-configured with baseURL and interceptors
```

### API Methods

```javascript
// src/services/ticketAPI.js
import ticketAPI from './services/ticketAPI';

// Upload file
const result = await ticketAPI.uploadFile(file);

// Create tickets
const result = await ticketAPI.createTickets(tickets, dryRun);

// Get project fields
const result = await ticketAPI.getProjectFields();

// Health check
const result = await ticketAPI.healthCheck();
```

## 🎨 Styling

### Tailwind CSS

All components use Tailwind CSS for styling:
```jsx
<div className="bg-blue-600 text-white p-4 rounded-lg">
  Styled with Tailwind
</div>
```

### Custom Configuration

Edit `tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      primary: {
        600: '#2563eb',
      }
    }
  }
}
```

### Global Styles

Edit `src/index.css` for global styles and animations.

## 🔄 State Management

### Component State Pattern

Using React `useState` and `useCallback`:

```jsx
const [uploaded, setUploaded] = useState(false);
const [tickets, setTickets] = useState([]);

const handleUpload = useCallback(async (file) => {
  const result = await uploadFile(file);
  setTickets(result.data.tickets);
}, []);
```

### Data Flow

```
User Action
    ↓
Handle Function (useCallback)
    ↓
API Call (Axios)
    ↓
Update State (useState)
    ↓
Re-render Component
```

## 📡 API Communication

### Request Example
```javascript
const response = await apiClient.post('/api/upload', formData, {
  headers: {
    'Content-Type': 'multipart/form-data'
  }
});
```

### Response Handling
```javascript
try {
  const result = await ticketAPI.uploadFile(file);
  if (result.success) {
    // Handle success
  }
} catch (error) {
  // Handle error
  console.error(error);
}
```

### Error Handling
```javascript
// API errors caught by interceptor
// Manual error handling in components
try {
  await apiClient.post(...);
} catch (error) {
  const errorMsg = error.response?.data?.message || error.message;
  toast.error(errorMsg);
}
```

## 🧪 Testing

### Manual Testing Workflow

1. **Start Backend**
   ```bash
   cd backend
   python -m app.main
   ```

2. **Start Frontend**
   ```bash
   cd frontend
   npm run dev
   ```

3. **Test Upload**
   - Click upload zone or drag file
   - Check parsed tickets

4. **Test Creation**
   - Try with dry-run first
   - Verify in logs
   - Check GitHub for created issues

5. **Test Error Handling**
   - Upload invalid file
   - Check error messages in logs
   - Verify UI updates correctly

## 🎯 Key Features

### 1. Drag & Drop Upload
```jsx
// Uses react-dropzone
const { getRootProps, getInputProps } = useDropzone({
  onDrop: handleDrop,
  accept: { 'application/vnd.ms-excel': [...] }
});
```

### 2. Progress Tracking
Real-time updates with:
- Upload progress bar
- Creation status
- Log updates

### 3. Dry-Run Mode
Test without creating actual issues:
```jsx
<input 
  type="checkbox" 
  checked={dryRunMode}
  onChange={(e) => setDryRunMode(e.target.checked)}
/>
```

### 4. Results Export
Download results as JSON:
```javascript
downloadJSON(results, 'results.json');
```

### 5. Logs Management
- Filter by level (error, warning, info, success)
- Expand log details
- Download logs as text file

## 🌍 Environment Variables

```env
# Backend API URL
VITE_API_URL=http://localhost:8000
```

Set different URL for production in `.env.production`:
```env
VITE_API_URL=https://api.example.com
```

## 🚀 Production Build

### Build Process
```bash
npm run build
```

Creates optimized `dist/` folder

### Deploy to Vercel
```bash
npm install -g vercel
vercel
```

### Deploy to Netlify
```bash
npm install -g netlify-cli
netlify deploy --prod --dir=dist
```

### Deploy to GitHub Pages
```bash
# Update vite.config.js
export default defineConfig({
  base: '/repo-name/',  // Your repo name
})

npm run build
# Deploy dist/ folder
```

## 📱 Responsive Design

All components are mobile-responsive:
- Mobile: `max-width: 640px`
- Tablet: `640px - 1024px`
- Desktop: `1024px+`

Test responsiveness:
```bash
# Open DevTools and use device emulation
```

## 🎛️ Configuration

### Tailwind Breakpoints
```javascript
// Use in className
// Default: sm, md, lg, xl, 2xl
<div className="md:flex lg:grid">
  Responsive
</div>
```

### API Configuration
```javascript
// src/services/apiClient.js
const API_BASE_URL = import.meta.env.VITE_API_URL;
// Defaults to localhost:8000
```

### Toast Notifications
```javascript
import toast from 'react-hot-toast';

toast.success('Success!');
toast.error('Error!');
toast.loading('Loading...');
```

## 🐛 Troubleshooting

### "Cannot find module" errors
```bash
rm -rf node_modules package-lock.json
npm install
```

### "CORS errors"
- Check backend CORS settings
- Verify frontend URL in CORS_ORIGINS
- Check browser console

### "API not responding"
- Verify backend is running
- Check API_BASE_URL in .env
- Check network tab in DevTools

### "Styling not applied"
- Rebuild Tailwind: `npm run dev`
- Clear cache: `rm -rf .vite`
- Check classname syntax

## 🧩 Integration with Backend

### API Flow

```
Frontend                Backend
   ↓                      ↓
Upload File -------→  Parse Excel
   ↓                      ↓
Preview Data ←------ Return Tickets
   ↓                      ↓
Create Tickets ----→ GitHub REST API
   ↓                      ↓
Show Results ←------ GraphQL Project API
```

## 📚 Dependencies

See `package.json`:
- react 18.2.0
- axios 1.6.2
- react-hot-toast 2.4.1
- react-dropzone 14.2.3
- tailwindcss 3.3.6
- vite 5.0.8

## 🎓 Learning Resources

- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
- [Tailwind CSS Documentation](https://tailwindcss.com/)
- [Axios Documentation](https://axios-http.com/)

---

**Built with ❤️ using React + Vite + Tailwind CSS**
