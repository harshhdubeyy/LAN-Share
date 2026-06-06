# LAN Share

LAN Share is a lightweight Flask-based file sharing application that enables users to upload, download, preview, and manage files across devices connected to the same local network (LAN/Wi-Fi).

The application automatically detects the host machine's local IP address and generates a QR code, allowing users to quickly connect from phones, tablets, and computers without manually entering the URL.

## Features

* File Upload Support
* File Download Functionality
* File Deletion Management
* QR Code-Based Access
* Local Network File Sharing
* Automatic Local IP Detection
* Multiple File Upload Support
* File Preview Support
* Responsive User Interface

## Tech Stack

### Backend

* Python
* Flask

### Frontend

* HTML
* CSS
* JavaScript

### Libraries

* qrcode
* Pillow

## Project Structure

```text
LAN-Share/
│
├── app.py
├── templates/
├── static/
├── uploads/
├── requirements.txt
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/harshhdubeyy/LAN-Share.git
cd LAN-Share
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

**macOS/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

## Usage

1. Start the Flask server.
2. Open the generated local network URL.
3. Scan the QR code or access the URL from another device connected to the same Wi-Fi network.
4. Upload, download, preview, and manage files.

## Screenshots

Add screenshots of the application interface here.

## Deployment Status

This application is designed for local network usage and is not currently configured for public internet deployment.

All devices must be connected to the same Wi-Fi or LAN network as the host machine.

## Future Enhancements

* User Authentication
* Drag-and-Drop File Uploads
* File Search and Filtering
* Transfer Progress Tracking
* Secure File Sharing
* Mobile Application Support
* Cloud Deployment Support


