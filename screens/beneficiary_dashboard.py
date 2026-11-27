
import streamlit as st
import secrets
import hashlib

from datetime import datetime, date
from utils.database import initialize_firebase


# =========================================================
# CONFIGURATION
# =========================================================

PAID_ITEMS = ["Wheat", "Cooking Oil", "Soap", "Pulses / Dal"]
FREE_ITEMS = ["Rice", "Ragi"]

TOTAL_RATION_AMOUNT = 100

STOCK_COLLECTION = "stock"
STOCK_DOCUMENT = "shop_inventory"

SCHEDULE_COLLECTION = "schedules"
BOOKING_COLLECTION = "bookings"
NOTIFICATION_COLLECTION = "notifications"


# =========================================================
# TRANSLATIONS
# =========================================================

TRANSLATIONS = {
    "en": {
        "app_subtitle": "Fair Price Shop | Beneficiary Portal",
        "dashboard": "🏠 Dashboard",
        "stock": "📦 Live Stock",
        "book": "🎟️ Book Token",
        "ticket": "🎫 My Ticket",
        "notifications": "🔔 Notifications",
        "profile": "👤 My Profile",
        "language": "Language",
        "welcome": "Welcome",
        "logout": "🚪 Logout",
        "category": "Category",
        "bpl_number": "BPL Number",
        "beneficiary_id": "Beneficiary ID",
        "shop_id": "Shop ID",
        "no_schedule": "No published schedule available for your category.",
        "schedule_heading": "📅 Your Distribution Schedule",
        "available_schedules": "Available Schedule Dates",
        "my_bookings": "My Bookings",
        "active_tickets": "Active Tickets",
        "total_slots": "Total Slots",
        "date": "Date",
        "session": "Session",
        "time": "Time",
        "morning": "Morning",
        "afternoon": "Afternoon",
        "select_schedule": "Select Distribution Schedule",
        "select_slot": "Select Time Slot",
        "book_heading": "🎟️ Book Your Ration Token",
        "your_category": "Your category",
        "slot_duration": "Slot duration",
        "minutes": "minutes",
        "all_booked": "All time slots for this session are already booked.",
        "ration_selection": "🍚 Ration Selection",
        "choose_two": "Select exactly TWO paid ration items.",
        "paid_items": "Choose any two paid ration items",
        "free_items": "Free ration items",
        "rice_free": "Rice — FREE",
        "ragi_free": "Ragi — FREE",
        "total": "Total Amount",
        "book_button": "Confirm Token Booking",
        "success": "Token booked successfully!",
        "booking_failed": "Booking failed",
        "select_two_error": "Please select exactly two paid ration items.",
        "active_booking": "You already have an active booking. Complete or cancel it before booking another token.",
        "no_ticket": "You have not booked any token yet.",
        "my_ticket": "🎫 My Ticket",
        "token": "Token",
        "items": "Items",
        "amount": "Amount",
        "status": "Status",
        "checkin": "I'm Arrived",
        "checkin_success": "Check-in successful! Your status is now Waiting.",
        "checkin_failed": "Check-in failed",
        "checkin_date": "Check-in is available on your booking date.",
        "waiting_message": "You have checked in. Please wait for your turn.",
        "serving_message": "Your ration distribution is in progress.",
        "completed_message": "Your ration distribution is completed.",
        "missed_message": "This token has been marked as Missed by the owner.",
        "cancelled_message": "This booking has been cancelled.",
        "booked": "Booked",
        "waiting": "Waiting",
        "serving": "Serving",
        "completed": "Completed",
        "missed": "Missed",
        "cancelled": "Cancelled",
        "stock_heading": "📦 Live Ration Stock",
        "stock_not_updated": "Owner has not updated the ration stock yet.",
        "last_updated": "Last updated by Owner",
        "stock_synced": "Stock information is synced from the Owner Dashboard.",
        "stock_refresh": "This page checks for stock changes every 2 seconds.",
        "refresh_stock": "🔄 Refresh Stock",
        "rice": "Rice",
        "ragi": "Ragi",
        "wheat": "Wheat",
        "pulses": "Pulses / Dal",
        "soap": "Soap",
        "oil": "Cooking Oil",
        "kg": "kg",
        "packets": "packets (1 kg each)",
        "pieces": "pieces",
        "notifications_heading": "🔔 Notification Centre",
        "total_notifications": "Total Notifications",
        "unread": "Unread",
        "read": "Read",
        "all": "All",
        "show_notifications": "Show notifications",
        "mark_read": "✓ Mark as Read",
        "mark_all_read": "✓ Mark All as Read",
        "no_notifications": "You don't have any notifications yet.",
        "new": "NEW",
        "category_label": "Category",
        "date_time": "DATE & TIME",
        "notification_error": "Unable to load notifications",
        "notification_update_error": "Unable to update notifications",
        "notification_read_error": "Unable to mark as read",
        "recently": "Recently",
        "profile_heading": "👤 My Profile",
        "my_details": "My Details",
        "name": "Name",
        "database_error": "Database connection error",
        "firebase_failed": "Firebase connection failed.",
        "missing_beneficiary": "Beneficiary information is missing. Please login again.",
        "missing_bpl": "BPL number is missing. Please login again.",
        "missing_name": "Beneficiary name is missing.",
        "dashboard_error": "Unable to load dashboard information",
        "read_marked": "All notifications marked as read.",
        "announcement": "Announcement",
        "general": "General",
        "checkin_not_allowed": "This booking cannot be checked in again.",
        "unauthorized": "You are not authorized to check in for this booking.",
        "missing_booking_id": "Booking record ID is missing.",
        "schedule_missing": "Schedule ID is missing.",
        "schedule_expired": "This schedule is no longer available.",
        "slot_taken": "This time slot has already been booked. Please select another slot.",
        "already_booked": "This time slot has already been booked.",
        "stock_error": "Unable to load live stock",
        "not_available": "Not available",
        "owner_stock_error": "Owner has not updated the ration stock yet.",
        "stock_updated": "Stock information is synced from the Owner Dashboard.",
        "checkin_only_today": "Check-in is available only on your booking date.",
        "stock_refresh_required": "Automatic refresh requires a newer Streamlit version."
    },

    "kn": {
        "app_subtitle": "ನ್ಯಾಯಬೆಲೆ ಅಂಗಡಿ | ಫಲಾನುಭವಿಗಳ ಪೋರ್ಟಲ್",
        "dashboard": "🏠 ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "stock": "📦 ಲೈವ್ ದಾಸ್ತಾನು",
        "book": "🎟️ ಟೋಕನ್ ಬುಕ್ ಮಾಡಿ",
        "ticket": "🎫 ನನ್ನ ಟಿಕೆಟ್",
        "notifications": "🔔 ಸೂಚನೆಗಳು",
        "profile": "👤 ನನ್ನ ಪ್ರೊಫೈಲ್",
        "language": "ಭಾಷೆ",
        "welcome": "ಸ್ವಾಗತ",
        "logout": "🚪 ಲಾಗ್ ಔಟ್",
        "category": "ವರ್ಗ",
        "bpl_number": "ಬಿಪಿಎಲ್ ಸಂಖ್ಯೆ",
        "beneficiary_id": "ಫಲಾನುಭವಿ ಐಡಿ",
        "shop_id": "ಅಂಗಡಿ ಐಡಿ",
        "no_schedule": "ನಿಮ್ಮ ವರ್ಗಕ್ಕೆ ಯಾವುದೇ ಪ್ರಕಟಿತ ವೇಳಾಪಟ್ಟಿ ಲಭ್ಯವಿಲ್ಲ.",
        "schedule_heading": "📅 ನಿಮ್ಮ ಪಡಿತರ ವಿತರಣಾ ವೇಳಾಪಟ್ಟಿ",
        "available_schedules": "ಲಭ್ಯವಿರುವ ವೇಳಾಪಟ್ಟಿಗಳು",
        "my_bookings": "ನನ್ನ ಬುಕ್ಕಿಂಗ್‌ಗಳು",
        "active_tickets": "ಸಕ್ರಿಯ ಟಿಕೆಟ್‌ಗಳು",
        "total_slots": "ಒಟ್ಟು ಸಮಯದ ಸ್ಲಾಟ್‌ಗಳು",
        "date": "ದಿನಾಂಕ",
        "session": "ಅವಧಿ",
        "time": "ಸಮಯ",
        "morning": "ಬೆಳಗಿನ ಅವಧಿ",
        "afternoon": "ಮಧ್ಯಾಹ್ನದ ಅವಧಿ",
        "select_schedule": "ವಿತರಣಾ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "select_slot": "ಸಮಯವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "book_heading": "🎟️ ನಿಮ್ಮ ಪಡಿತರ ಟೋಕನ್ ಬುಕ್ ಮಾಡಿ",
        "your_category": "ನಿಮ್ಮ ವರ್ಗ",
        "slot_duration": "ಸ್ಲಾಟ್ ಅವಧಿ",
        "minutes": "ನಿಮಿಷಗಳು",
        "all_booked": "ಈ ಅವಧಿಯ ಎಲ್ಲಾ ಸಮಯದ ಸ್ಲಾಟ್‌ಗಳು ಬುಕ್ ಆಗಿವೆ.",
        "ration_selection": "🍚 ಪಡಿತರ ಆಯ್ಕೆ",
        "choose_two": "ನಿಖರವಾಗಿ ಎರಡು ಪಾವತಿಸಬೇಕಾದ ಪಡಿತರ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "paid_items": "ಯಾವುದೇ ಎರಡು ಪಾವತಿಸಬೇಕಾದ ಪಡಿತರ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "free_items": "ಉಚಿತ ಪಡಿತರ ವಸ್ತುಗಳು",
        "rice_free": "ಅಕ್ಕಿ — ಉಚಿತ",
        "ragi_free": "ರಾಗಿ — ಉಚಿತ",
        "total": "ಒಟ್ಟು ಮೊತ್ತ",
        "book_button": "ಟೋಕನ್ ಬುಕ್ಕಿಂಗ್ ಖಚಿತಪಡಿಸಿ",
        "success": "ಟೋಕನ್ ಯಶಸ್ವಿಯಾಗಿ ಬುಕ್ ಆಗಿದೆ!",
        "booking_failed": "ಬುಕ್ಕಿಂಗ್ ವಿಫಲವಾಗಿದೆ",
        "select_two_error": "ದಯವಿಟ್ಟು ನಿಖರವಾಗಿ ಎರಡು ಪಾವತಿಸಬೇಕಾದ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "active_booking": "ನಿಮಗೆ ಈಗಾಗಲೇ ಸಕ್ರಿಯ ಬುಕ್ಕಿಂಗ್ ಇದೆ. ಮತ್ತೊಂದು ಟೋಕನ್ ಬುಕ್ ಮಾಡುವ ಮೊದಲು ಅದನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ ಅಥವಾ ರದ್ದುಮಾಡಿ.",
        "no_ticket": "ನೀವು ಇನ್ನೂ ಯಾವುದೇ ಟೋಕನ್ ಬುಕ್ ಮಾಡಿಲ್ಲ.",
        "my_ticket": "🎫 ನನ್ನ ಟಿಕೆಟ್",
        "token": "ಟೋಕನ್",
        "items": "ವಸ್ತುಗಳು",
        "amount": "ಮೊತ್ತ",
        "status": "ಸ್ಥಿತಿ",
        "checkin": "ನಾನು ಬಂದಿದ್ದೇನೆ",
        "checkin_success": "ಚೆಕ್-ಇನ್ ಯಶಸ್ವಿಯಾಗಿದೆ! ನಿಮ್ಮ ಸ್ಥಿತಿ ಕಾಯುವಿಕೆ ಆಗಿದೆ.",
        "checkin_failed": "ಚೆಕ್-ಇನ್ ವಿಫಲವಾಗಿದೆ",
        "checkin_date": "ನಿಮ್ಮ ಬುಕ್ಕಿಂಗ್ ದಿನದಂದು ಮಾತ್ರ ಚೆಕ್-ಇನ್ ಮಾಡಬಹುದು.",
        "waiting_message": "ನೀವು ಚೆಕ್-ಇನ್ ಮಾಡಿದ್ದೀರಿ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ಸರದಿಗಾಗಿ ಕಾಯಿರಿ.",
        "serving_message": "ನಿಮ್ಮ ಪಡಿತರ ವಿತರಣೆ ನಡೆಯುತ್ತಿದೆ.",
        "completed_message": "ನಿಮ್ಮ ಪಡಿತರ ವಿತರಣೆ ಪೂರ್ಣಗೊಂಡಿದೆ.",
        "missed_message": "ನಿಮ್ಮ ಟೋಕನ್ ಅನ್ನು ಮಾಲೀಕರು ತಪ್ಪಿದ ಟೋಕನ್ ಎಂದು ಗುರುತಿಸಿದ್ದಾರೆ.",
        "cancelled_message": "ಈ ಬುಕ್ಕಿಂಗ್ ರದ್ದಾಗಿದೆ.",
        "booked": "ಬುಕ್ ಆಗಿದೆ",
        "waiting": "ಕಾಯುವಿಕೆ",
        "serving": "ವಿತರಣೆ ನಡೆಯುತ್ತಿದೆ",
        "completed": "ಪೂರ್ಣಗೊಂಡಿದೆ",
        "missed": "ತಪ್ಪಿದ ಟೋಕನ್",
        "cancelled": "ರದ್ದಾಗಿದೆ",
        "stock_heading": "📦 ಲೈವ್ ಪಡಿತರ ದಾಸ್ತಾನು",
        "stock_not_updated": "ಅಂಗಡಿ ಮಾಲೀಕರು ಇನ್ನೂ ದಾಸ್ತಾನು ನವೀಕರಿಸಿಲ್ಲ.",
        "last_updated": "ಮಾಲೀಕರು ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ ಸಮಯ",
        "stock_synced": "ದಾಸ್ತಾನು ಮಾಹಿತಿಯನ್ನು ಮಾಲೀಕರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ನಿಂದ ಪಡೆಯಲಾಗುತ್ತಿದೆ.",
        "stock_refresh": "ಈ ಪುಟವು ಪ್ರತಿ 2 ಸೆಕೆಂಡಿಗೆ ದಾಸ್ತಾನು ಬದಲಾವಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.",
        "refresh_stock": "🔄 ದಾಸ್ತಾನು ನವೀಕರಿಸಿ",
        "rice": "ಅಕ್ಕಿ",
        "ragi": "ರಾಗಿ",
        "wheat": "ಗೋಧಿ",
        "pulses": "ಬೇಳೆ / ದಾಲ್",
        "soap": "ಸಾಬೂನು",
        "oil": "ಅಡುಗೆ ಎಣ್ಣೆ",
        "kg": "ಕೆ.ಜಿ.",
        "packets": "ಪ್ಯಾಕೆಟ್‌ಗಳು (ತಲಾ 1 ಕೆ.ಜಿ.)",
        "pieces": "ತುಂಡುಗಳು",
        "notifications_heading": "🔔 ಸೂಚನೆಗಳ ಕೇಂದ್ರ",
        "total_notifications": "ಒಟ್ಟು ಸೂಚನೆಗಳು",
        "unread": "ಓದದವು",
        "read": "ಓದಲಾಗಿದೆ",
        "all": "ಎಲ್ಲಾ",
        "show_notifications": "ಸೂಚನೆಗಳನ್ನು ತೋರಿಸಿ",
        "mark_read": "✓ ಓದಲಾಗಿದೆ ಎಂದು ಗುರುತಿಸಿ",
        "mark_all_read": "✓ ಎಲ್ಲವನ್ನೂ ಓದಲಾಗಿದೆ ಎಂದು ಗುರುತಿಸಿ",
        "no_notifications": "ನಿಮಗೆ ಇನ್ನೂ ಯಾವುದೇ ಸೂಚನೆಗಳಿಲ್ಲ.",
        "new": "ಹೊಸದು",
        "category_label": "ವರ್ಗ",
        "date_time": "ದಿನಾಂಕ ಮತ್ತು ಸಮಯ",
        "notification_error": "ಸೂಚನೆಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "notification_update_error": "ಸೂಚನೆಗಳನ್ನು ನವೀಕರಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "notification_read_error": "ಓದಲಾಗಿದೆ ಎಂದು ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "recently": "ಇತ್ತೀಚೆಗೆ",
        "profile_heading": "👤 ನನ್ನ ಪ್ರೊಫೈಲ್",
        "my_details": "ನನ್ನ ವಿವರಗಳು",
        "name": "ಹೆಸರು",
        "database_error": "ಡೇಟಾಬೇಸ್ ಸಂಪರ್ಕ ದೋಷ",
        "firebase_failed": "ಫೈರ್‌ಬೇಸ್ ಸಂಪರ್ಕ ವಿಫಲವಾಗಿದೆ.",
        "missing_beneficiary": "ಫಲಾನುಭವಿಯ ಮಾಹಿತಿ ಲಭ್ಯವಿಲ್ಲ. ದಯವಿಟ್ಟು ಮತ್ತೆ ಲಾಗಿನ್ ಮಾಡಿ.",
        "missing_bpl": "ಬಿಪಿಎಲ್ ಸಂಖ್ಯೆ ಲಭ್ಯವಿಲ್ಲ. ದಯವಿಟ್ಟು ಮತ್ತೆ ಲಾಗಿನ್ ಮಾಡಿ.",
        "missing_name": "ಫಲಾನುಭವಿಯ ಹೆಸರು ಲಭ್ಯವಿಲ್ಲ.",
        "dashboard_error": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಮಾಹಿತಿಯನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "read_marked": "ಎಲ್ಲಾ ಸೂಚನೆಗಳನ್ನು ಓದಲಾಗಿದೆ ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ.",
        "announcement": "ಪ್ರಕಟಣೆ",
        "general": "ಸಾಮಾನ್ಯ",
        "checkin_not_allowed": "ಈ ಬುಕ್ಕಿಂಗ್‌ಗೆ ಮತ್ತೆ ಚೆಕ್-ಇನ್ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ.",
        "unauthorized": "ಈ ಬುಕ್ಕಿಂಗ್‌ಗೆ ಚೆಕ್-ಇನ್ ಮಾಡಲು ನಿಮಗೆ ಅನುಮತಿ ಇಲ್ಲ.",
        "missing_booking_id": "ಬುಕ್ಕಿಂಗ್ ದಾಖಲೆ ಐಡಿ ಲಭ್ಯವಿಲ್ಲ.",
        "schedule_missing": "ವೇಳಾಪಟ್ಟಿ ಐಡಿ ಲಭ್ಯವಿಲ್ಲ.",
        "schedule_expired": "ಈ ವೇಳಾಪಟ್ಟಿ ಇನ್ನು ಲಭ್ಯವಿಲ್ಲ.",
        "slot_taken": "ಈ ಸಮಯ ಈಗಾಗಲೇ ಬುಕ್ ಆಗಿದೆ. ದಯವಿಟ್ಟು ಬೇರೆ ಸಮಯ ಆಯ್ಕೆಮಾಡಿ.",
        "already_booked": "ಈ ಸಮಯದ ಸ್ಲಾಟ್ ಈಗಾಗಲೇ ಬುಕ್ ಆಗಿದೆ.",
        "stock_error": "ಲೈವ್ ದಾಸ್ತಾನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "not_available": "ಲಭ್ಯವಿಲ್ಲ",
        "owner_stock_error": "ಅಂಗಡಿ ಮಾಲೀಕರು ಇನ್ನೂ ದಾಸ್ತಾನು ನವೀಕರಿಸಿಲ್ಲ.",
        "stock_updated": "ದಾಸ್ತಾನು ಮಾಹಿತಿಯನ್ನು ಮಾಲೀಕರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ನಿಂದ ಪಡೆಯಲಾಗುತ್ತಿದೆ.",
        "checkin_only_today": "ನಿಮ್ಮ ಬುಕ್ಕಿಂಗ್ ದಿನದಂದು ಮಾತ್ರ ಚೆಕ್-ಇನ್ ಮಾಡಬಹುದು.",
        "stock_refresh_required": "ಸ್ವಯಂಚಾಲಿತ ನವೀಕರಣಕ್ಕೆ ಹೊಸ Streamlit ಆವೃತ್ತಿ ಅಗತ್ಯವಿದೆ."
    },

    "hi": {
        "app_subtitle": "उचित मूल्य की दुकान | लाभार्थी पोर्टल",
        "dashboard": "🏠 डैशबोर्ड",
        "stock": "📦 लाइव स्टॉक",
        "book": "🎟️ टोकन बुक करें",
        "ticket": "🎫 मेरा टिकट",
        "notifications": "🔔 सूचनाएं",
        "profile": "👤 मेरी प्रोफ़ाइल",
        "language": "भाषा",
        "welcome": "स्वागत है",
        "logout": "🚪 लॉग आउट",
        "category": "श्रेणी",
        "bpl_number": "बीपीएल नंबर",
        "beneficiary_id": "लाभार्थी आईडी",
        "shop_id": "दुकान आईडी",
        "no_schedule": "आपकी श्रेणी के लिए कोई प्रकाशित शेड्यूल उपलब्ध नहीं है।",
        "schedule_heading": "📅 आपका राशन वितरण शेड्यूल",
        "available_schedules": "उपलब्ध शेड्यूल तिथियां",
        "my_bookings": "मेरी बुकिंग",
        "active_tickets": "सक्रिय टिकट",
        "total_slots": "कुल स्लॉट",
        "date": "तारीख",
        "session": "सत्र",
        "time": "समय",
        "morning": "सुबह",
        "afternoon": "दोपहर",
        "select_schedule": "वितरण शेड्यूल चुनें",
        "select_slot": "समय चुनें",
        "book_heading": "🎟️ अपना राशन टोकन बुक करें",
        "your_category": "आपकी श्रेणी",
        "slot_duration": "स्लॉट अवधि",
        "minutes": "मिनट",
        "all_booked": "इस सत्र के सभी समय स्लॉट बुक हो चुके हैं।",
        "ration_selection": "🍚 राशन का चयन",
        "choose_two": "ठीक दो भुगतान वाले राशन आइटम चुनें।",
        "paid_items": "कोई भी दो भुगतान वाले राशन आइटम चुनें",
        "free_items": "मुफ्त राशन आइटम",
        "rice_free": "चावल — मुफ्त",
        "ragi_free": "रागी — मुफ्त",
        "total": "कुल राशि",
        "book_button": "टोकन बुकिंग की पुष्टि करें",
        "success": "टोकन सफलतापूर्वक बुक हुआ!",
        "booking_failed": "बुकिंग विफल हुई",
        "select_two_error": "कृपया ठीक दो भुगतान वाले राशन आइटम चुनें।",
        "active_booking": "आपकी पहले से एक सक्रिय बुकिंग है। दूसरा टोकन बुक करने से पहले इसे पूरा करें या रद्द करें।",
        "no_ticket": "आपने अभी तक कोई टोकन बुक नहीं किया है।",
        "my_ticket": "🎫 मेरा टिकट",
        "token": "टोकन",
        "items": "वस्तुएं",
        "amount": "राशि",
        "status": "स्थिति",
        "checkin": "मैं आ गया/गई हूं",
        "checkin_success": "चेक-इन सफल हुआ! आपकी स्थिति प्रतीक्षा में है।",
        "checkin_failed": "चेक-इन विफल हुआ",
        "checkin_date": "चेक-इन केवल आपकी बुकिंग की तारीख पर उपलब्ध है।",
        "waiting_message": "आपने चेक-इन कर लिया है। कृपया अपनी बारी की प्रतीक्षा करें।",
        "serving_message": "आपका राशन वितरण जारी है।",
        "completed_message": "आपका राशन वितरण पूरा हो गया है।",
        "missed_message": "मालिक ने इस टोकन को छूटा हुआ चिह्नित किया है।",
        "cancelled_message": "यह बुकिंग रद्द कर दी गई है।",
        "booked": "बुक किया गया",
        "waiting": "प्रतीक्षा में",
        "serving": "वितरण जारी",
        "completed": "पूरा हुआ",
        "missed": "छूटा हुआ",
        "cancelled": "रद्द",
        "stock_heading": "📦 लाइव राशन स्टॉक",
        "stock_not_updated": "दुकान मालिक ने अभी तक राशन स्टॉक अपडेट नहीं किया है।",
        "last_updated": "मालिक द्वारा अंतिम अपडेट",
        "stock_synced": "स्टॉक की जानकारी मालिक के डैशबोर्ड से सिंक की गई है।",
        "stock_refresh": "यह पेज हर 2 सेकंड में स्टॉक में बदलाव जांचता है।",
        "refresh_stock": "🔄 स्टॉक रीफ्रेश करें",
        "rice": "चावल",
        "ragi": "रागी",
        "wheat": "गेहूं",
        "pulses": "दाल",
        "soap": "साबुन",
        "oil": "खाने का तेल",
        "kg": "किलो",
        "packets": "पैकेट (प्रत्येक 1 किलो)",
        "pieces": "टुकड़े",
        "notifications_heading": "🔔 सूचना केंद्र",
        "total_notifications": "कुल सूचनाएं",
        "unread": "अपठित",
        "read": "पढ़ा गया",
        "all": "सभी",
        "show_notifications": "सूचनाएं दिखाएं",
        "mark_read": "✓ पढ़ा हुआ चिह्नित करें",
        "mark_all_read": "✓ सभी को पढ़ा हुआ चिह्नित करें",
        "no_notifications": "आपके पास अभी कोई सूचना नहीं है।",
        "new": "नया",
        "category_label": "श्रेणी",
        "date_time": "तारीख और समय",
        "notification_error": "सूचनाएं लोड नहीं हो सकीं",
        "notification_update_error": "सूचनाएं अपडेट नहीं हो सकीं",
        "notification_read_error": "पढ़ा हुआ चिह्नित नहीं हो सका",
        "recently": "हाल ही में",
        "profile_heading": "👤 मेरी प्रोफ़ाइल",
        "my_details": "मेरा विवरण",
        "name": "नाम",
        "database_error": "डेटाबेस कनेक्शन त्रुटि",
        "firebase_failed": "फायरबेस कनेक्शन विफल हुआ।",
        "missing_beneficiary": "लाभार्थी की जानकारी उपलब्ध नहीं है। कृपया फिर से लॉगिन करें।",
        "missing_bpl": "बीपीएल नंबर उपलब्ध नहीं है। कृपया फिर से लॉगिन करें।",
        "missing_name": "लाभार्थी का नाम उपलब्ध नहीं है।",
        "dashboard_error": "डैशबोर्ड की जानकारी लोड नहीं हो सकी",
        "read_marked": "सभी सूचनाओं को पढ़ा हुआ चिह्नित किया गया है।",
        "announcement": "घोषणा",
        "general": "सामान्य",
        "checkin_not_allowed": "इस बुकिंग के लिए दोबारा चेक-इन नहीं किया जा सकता।",
        "unauthorized": "आपको इस बुकिंग के लिए चेक-इन करने की अनुमति नहीं है।",
        "missing_booking_id": "बुकिंग रिकॉर्ड आईडी उपलब्ध नहीं है।",
        "schedule_missing": "शेड्यूल आईडी उपलब्ध नहीं है।",
        "schedule_expired": "यह शेड्यूल अब उपलब्ध नहीं है।",
        "slot_taken": "यह समय स्लॉट पहले ही बुक हो चुका है। कृपया दूसरा समय चुनें।",
        "already_booked": "यह समय स्लॉट पहले ही बुक हो चुका है।",
        "stock_error": "लाइव स्टॉक लोड नहीं हो सका",
        "not_available": "उपलब्ध नहीं",
        "owner_stock_error": "दुकान मालिक ने अभी तक राशन स्टॉक अपडेट नहीं किया है।",
        "stock_updated": "स्टॉक की जानकारी मालिक के डैशबोर्ड से सिंक की गई है।",
        "checkin_only_today": "चेक-इन केवल आपकी बुकिंग की तारीख पर उपलब्ध है।",
        "stock_refresh_required": "स्वचालित रीफ्रेश के लिए नया Streamlit संस्करण आवश्यक है।"
    }
}


# =========================================================
# TRANSLATION HELPERS
# =========================================================

def tr(key):
    language = st.session_state.get("beneficiary_language", "en")
    return TRANSLATIONS.get(language, TRANSLATIONS["en"]).get(key, key)


def translated_category(category):
    mapping = {
        "General": {
            "en": "General",
            "kn": "ಸಾಮಾನ್ಯ",
            "hi": "सामान्य"
        },
        "Senior Citizen": {
            "en": "Senior Citizen",
            "kn": "ಹಿರಿಯ ನಾಗರಿಕರು",
            "hi": "वरिष्ठ नागरिक"
        },
        "Person with Disability": {
            "en": "Person with Disability",
            "kn": "ವಿಕಲಚೇತನರು",
            "hi": "दिव्यांग व्यक्ति"
        }
    }

    language = st.session_state.get("beneficiary_language", "en")
    return mapping.get(category, mapping["General"]).get(language, category)


def translated_session(session):
    mapping = {
        "Morning": "morning",
        "Afternoon": "afternoon"
    }

    key = mapping.get(session)
    return tr(key) if key else session


def translated_status(status):
    mapping = {
        "Booked": "booked",
        "Waiting": "waiting",
        "Serving": "serving",
        "Completed": "completed",
        "Missed": "missed",
        "Cancelled": "cancelled"
    }

    key = mapping.get(status)
    return tr(key) if key else status


def translated_item(item):
    mapping = {
        "Rice": "rice",
        "Ragi": "ragi",
        "Wheat": "wheat",
        "Pulses / Dal": "pulses",
        "Soap": "soap",
        "Cooking Oil": "oil"
    }

    key = mapping.get(item)
    return tr(key) if key else item


# =========================================================
# PAGE DESIGN
# =========================================================

def apply_beneficiary_design():
    st.markdown("""
    <style>
    [data-testid="stSidebar"] {display:none;}
    .stApp {background:#f5f8f6;}
    .block-container {
        max-width:1250px;
        padding-top:1.5rem;
        padding-bottom:2rem;
    }
    .main-header {
        background:linear-gradient(120deg,#064e3b,#15803d);
        padding:22px 28px;
        border-radius:16px;
        color:white;
        margin-bottom:20px;
    }
    .main-header h1 {
        color:white;
        font-size:30px;
        margin:0;
    }
    .main-header p {
        color:#dcfce7;
        margin:5px 0 0 0;
        font-size:14px;
    }
    .section-heading {
        color:#14532d;
        font-size:23px;
        font-weight:700;
        margin-bottom:15px;
    }
    div[role="radiogroup"] {gap:8px;}
    div[role="radiogroup"] label {
        background:white;
        border:1px solid #dce9df;
        border-radius:9px;
        padding:9px 14px;
    }
    div[role="radiogroup"] label:hover {border-color:#15803d;}
    div.stButton > button {
        border-radius:9px;
        min-height:40px;
        font-weight:600;
    }
    div.stButton > button[kind="primary"] {
        background:#15803d;
        border-color:#15803d;
    }
    div[data-testid="stMetric"] {
        background:white;
        border:1px solid #e2eee5;
        padding:16px;
        border-radius:12px;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius:12px;
    }
    </style>
    """, unsafe_allow_html=True)


# =========================================================
# GENERAL HELPERS
# =========================================================

def get_value(data, *keys, default=""):
    if not isinstance(data, dict):
        return default

    for key in keys:
        value = data.get(key)

        if value is not None and value != "":
            return value

    return default


def normalize_category(category):
    value = str(category or "").strip().lower()

    if any(word in value for word in [
        "senior", "old", "elder", "ಹಿರಿಯ", "वरिष्ठ"
    ]):
        return "Senior Citizen"

    if any(word in value for word in [
        "disability", "disabled", "handicap",
        "differently abled", "ವಿಕಲಚೇತನ", "दिव्यांग"
    ]):
        return "Person with Disability"

    if value in ["special", "special category"]:
        return "Special"

    return "General"


def get_beneficiary_details(beneficiary):
    return {
        "name": str(get_value(
            beneficiary, "name", "beneficiary_name"
        )),
        "bpl_number": str(get_value(
            beneficiary, "bpl_number", "ration_card_number", "bpl_no"
        )),
        "beneficiary_id": str(get_value(
            beneficiary, "beneficiary_id", "id"
        )),
        "shop_id": str(get_value(
            beneficiary, "shop_id", "shopId", default="SHOP001"
        )),
        "category": normalize_category(get_value(
            beneficiary, "category", "beneficiary_category",
            "beneficiary_type", "user_type", "type",
            default="General"
        ))
    }


# =========================================================
# DATE HELPERS
# =========================================================

def get_schedule_date(schedule):
    value = schedule.get("date", "")

    if isinstance(value, datetime):
        return value.date()

    if isinstance(value, date):
        return value

    if hasattr(value, "to_datetime"):
        try:
            return value.to_datetime().date()
        except Exception:
            pass

    if value is None or str(value).strip() == "":
        return None

    value = str(value).strip()

    date_formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%Y/%m/%d"
    ]

    for date_format in date_formats:
        try:
            return datetime.strptime(value, date_format).date()
        except (ValueError, TypeError):
            continue

    try:
        return datetime.fromisoformat(
            value.replace("Z", "+00:00")
        ).date()
    except (ValueError, TypeError):
        return None


def format_date(value):
    schedule_date = get_schedule_date({"date": value})

    if schedule_date:
        return schedule_date.strftime("%d %B %Y")

    return str(value)


def schedule_sort_key(schedule):
    schedule_date = get_schedule_date(schedule)

    session = str(schedule.get("session", "")).strip().lower()
    session_order = 0 if session == "morning" else 1

    return (schedule_date or date.max, session_order)


# =========================================================
# FIREBASE DATA
# =========================================================

def load_stock(db):
    document = (
        db.collection(STOCK_COLLECTION)
        .document(STOCK_DOCUMENT)
        .get()
    )

    if document.exists:
        return document.to_dict() or {}

    return {}


def load_published_schedules(db):
    schedules = []

    try:
        documents = db.collection(SCHEDULE_COLLECTION).stream()

        for document in documents:
            data = document.to_dict() or {}

            status = str(data.get("status", "")).strip().lower()

            if status != "published":
                continue

            data["document_id"] = document.id

            if not data.get("schedule_id"):
                data["schedule_id"] = document.id

            schedules.append(data)

        schedules.sort(key=schedule_sort_key)

    except Exception as error:
        st.error(f"Unable to load schedules: {error}")

    return schedules


def load_all_bookings(db):
    documents = db.collection(BOOKING_COLLECTION).stream()
    bookings = []

    for document in documents:
        data = document.to_dict()

        if data:
            data["document_id"] = document.id
            bookings.append(data)

    return bookings


# =========================================================
# SCHEDULE FILTERING
# =========================================================

def get_eligible_schedules(schedules, category):
    beneficiary_category = normalize_category(category)

    today = date.today()
    eligible = []

    for schedule in schedules:
        status = str(schedule.get("status", "")).strip().lower()

        if status != "published":
            continue

        schedule_date = get_schedule_date(schedule)

        if schedule_date is None or schedule_date < today:
            continue

        allowed_categories = schedule.get("eligible_categories")

        if isinstance(allowed_categories, str):
            allowed_categories = [allowed_categories]

        if not isinstance(allowed_categories, list) or not allowed_categories:
            schedule_category = normalize_category(
                schedule.get("category", "General")
            )

            if schedule_category == "Special":
                allowed_categories = [
                    "Senior Citizen",
                    "Person with Disability"
                ]
            else:
                allowed_categories = [schedule_category]

        normalized_categories = [
            normalize_category(item)
            for item in allowed_categories
        ]

        if beneficiary_category in normalized_categories:
            eligible.append(schedule)

    eligible.sort(key=schedule_sort_key)

    return eligible


# =========================================================
# SLOT HELPERS
# =========================================================

def get_schedule_slots(schedule):
    slots = []

    for slot in schedule.get("slots", []):
        if isinstance(slot, dict):
            label = slot.get("label", "")

            if not label:
                label = (
                    f"{slot.get('start', '')} - "
                    f"{slot.get('end', '')}"
                )

            if label:
                slots.append(label)

        elif isinstance(slot, str):
            slots.append(slot)

    return slots


def get_booked_slot_keys(bookings, shop_id):
    booked_slots = set()

    for booking in bookings:
        if booking.get("status") == "Cancelled":
            continue

        booking_shop = str(
            booking.get("shop_id", "SHOP001")
        )

        if booking_shop != str(shop_id):
            continue

        schedule_id = booking.get("schedule_id", "")
        slot_time = booking.get("slot_time", "")

        if schedule_id and slot_time:
            booked_slots.add((str(schedule_id), str(slot_time)))

    return booked_slots


# =========================================================
# BOOKING LOOKUP
# =========================================================

def is_my_booking(booking, beneficiary_details):
    my_bpl = beneficiary_details["bpl_number"]
    my_id = beneficiary_details["beneficiary_id"]

    booking_bpl = str(booking.get("bpl_number", ""))
    booking_id = str(booking.get("beneficiary_id", ""))

    if my_bpl and booking_bpl == my_bpl:
        return True

    if my_id and booking_id == my_id:
        return True

    return False


def get_my_bookings(bookings, beneficiary_details):
    my_bookings = [
        booking for booking in bookings
        if is_my_booking(booking, beneficiary_details)
    ]

    my_bookings.sort(
        key=lambda item: (
            str(item.get("schedule_date", "")),
            str(item.get("slot_time", ""))
        ),
        reverse=True
    )

    return my_bookings


# =========================================================
# TOKEN GENERATION
# =========================================================

def generate_token():
    return secrets.token_hex(2).upper()


def generate_booking_id(shop_id, schedule_id, slot_time):
    raw_value = f"{shop_id}|{schedule_id}|{slot_time}"

    return hashlib.sha256(raw_value.encode()).hexdigest()


# =========================================================
# BOOK TOKEN
# =========================================================

def create_booking(
    db,
    beneficiary_details,
    schedule,
    slot_time,
    selected_items,
    bookings
):
    if len(selected_items) != 2:
        raise ValueError(tr("select_two_error"))

    shop_id = beneficiary_details["shop_id"]

    schedule_id = schedule.get(
        "schedule_id",
        schedule.get("document_id", "")
    )

    if not schedule_id:
        raise ValueError(tr("schedule_missing"))

    schedule_date = get_schedule_date(schedule)

    if schedule_date is None or schedule_date < date.today():
        raise ValueError(tr("schedule_expired"))

    booked_slots = get_booked_slot_keys(bookings, shop_id)

    if (str(schedule_id), str(slot_time)) in booked_slots:
        raise ValueError(tr("slot_taken"))

    booking_id = generate_booking_id(
        shop_id, schedule_id, slot_time
    )

    booking_ref = (
        db.collection(BOOKING_COLLECTION)
        .document(booking_id)
    )

    booking_data = {
        "beneficiary_name": beneficiary_details["name"],
        "bpl_number": beneficiary_details["bpl_number"],
        "beneficiary_id": beneficiary_details["beneficiary_id"],
        "shop_id": shop_id,
        "category": beneficiary_details["category"],
        "schedule_id": schedule_id,
        "schedule_date": schedule_date.strftime("%Y-%m-%d"),
        "booking_date": schedule_date.strftime("%Y-%m-%d"),
        "session": schedule.get("session", ""),
        "slot_time": slot_time,
        "token": generate_token(),
        "items": selected_items,
        "total_amount": TOTAL_RATION_AMOUNT,
        "status": "Booked",
        "check_in": False,
        "created_at": datetime.now()
    }

    existing = booking_ref.get()

    if existing.exists:
        existing_data = existing.to_dict() or {}

        if existing_data.get("status") != "Cancelled":
            raise ValueError(tr("already_booked"))

        booking_ref.set(booking_data)

    else:
        booking_ref.create(booking_data)

    return booking_data


# =========================================================
# CHECK-IN
# =========================================================

def check_in_beneficiary(db, booking, beneficiary_details):
    if not is_my_booking(booking, beneficiary_details):
        raise ValueError(tr("unauthorized"))

    booking_date = booking.get(
        "schedule_date",
        booking.get("booking_date", "")
    )

    parsed_date = get_schedule_date({"date": booking_date})

    if parsed_date != date.today():
        raise ValueError(tr("checkin_only_today"))

    if booking.get("status") != "Booked":
        raise ValueError(tr("checkin_not_allowed"))

    document_id = booking.get("document_id")

    if not document_id:
        raise ValueError(tr("missing_booking_id"))

    db.collection(BOOKING_COLLECTION).document(document_id).update({
        "status": "Waiting",
        "check_in": True,
        "check_in_time": datetime.now()
    })


# =========================================================
# NOTIFICATION HELPERS
# =========================================================

def notification_belongs_to_beneficiary(
    notification,
    beneficiary_details
):
    target_type = str(
        notification.get("target_type", "all")
    ).lower()

    target_id = str(
        notification.get("beneficiary_id", "")
    )

    target_bpl = str(
        notification.get("bpl_number", "")
    )

    target_shop = str(
        notification.get("shop_id", "")
    )

    my_id = beneficiary_details["beneficiary_id"]
    my_bpl = beneficiary_details["bpl_number"]
    my_shop = beneficiary_details["shop_id"]

    if target_type in ["all", "everyone", "all_beneficiaries"]:
        return True

    if target_type in ["shop", "shop_beneficiaries"]:
        return bool(my_shop) and target_shop == my_shop

    if target_type in ["individual", "beneficiary", "selected"]:
        return (
            (target_id and target_id == my_id)
            or
            (target_bpl and target_bpl == my_bpl)
        )

    if target_id or target_bpl:
        return (
            (target_id and target_id == my_id)
            or
            (target_bpl and target_bpl == my_bpl)
        )

    return False


def load_my_notifications(db, beneficiary_details):
    documents = db.collection(NOTIFICATION_COLLECTION).stream()

    notifications = []

    for document in documents:
        data = document.to_dict() or {}
        data["document_id"] = document.id

        if notification_belongs_to_beneficiary(
            data,
            beneficiary_details
        ):
            notifications.append(data)

    notifications.sort(
        key=lambda item: str(item.get("created_at", "")),
        reverse=True
    )

    return notifications


def format_notification_time(value):
    if not value:
        return tr("recently")

    if hasattr(value, "strftime"):
        return value.strftime("%d %b %Y, %I:%M %p")

    try:
        parsed = datetime.fromisoformat(
            str(value).replace("Z", "+00:00")
        )

        return parsed.strftime("%d %b %Y, %I:%M %p")

    except (ValueError, TypeError):
        return str(value)


def mark_notification_read(db, notification_id):
    db.collection(NOTIFICATION_COLLECTION).document(
        notification_id
    ).update({
        "is_read": True,
        "read_at": datetime.now()
    })


def mark_all_notifications_read(db, notifications):
    batch = db.batch()

    for notification in notifications:
        if not notification.get("is_read", False):
            ref = (
                db.collection(NOTIFICATION_COLLECTION)
                .document(notification["document_id"])
            )

            batch.update(ref, {
                "is_read": True,
                "read_at": datetime.now()
            })

    batch.commit()


# =========================================================
# MULTILINGUAL NOTIFICATION DISPLAY
# =========================================================

def get_translated_notification(notification):
    """
    Display the notification in the beneficiary's
    currently selected language.

    Kannada/Hindi notifications will never fall back
    to the original English title or message.
    """

    # Get the selected language
    language = (
        st.session_state.get("beneficiary_language")
        or st.session_state.get("language")
        or "en"
    )

    # Normalize language values
    language_map = {
        "English": "en",
        "ಕನ್ನಡ": "kn",
        "हिन्दी": "hi",
        "en": "en",
        "kn": "kn",
        "hi": "hi"
    }

    language = language_map.get(
        str(language).strip(),
        "en"
    )

    # Localized fallback messages
    fallback_text = {
        "en": {
            "title": "SmartRation AI Notification",
            "message": (
                "This notification is not available "
                "in your selected language."
            )
        },

        "kn": {
            "title": "SmartRation AI ಅಧಿಸೂಚನೆ",
            "message": (
                "ಈ ಅಧಿಸೂಚನೆಯು ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ "
                "ಭಾಷೆಯಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲ."
            )
        },

        "hi": {
            "title": "SmartRation AI सूचना",
            "message": (
                "यह सूचना आपकी चुनी हुई भाषा में "
                "उपलब्ध नहीं है।"
            )
        }
    }

    # Read notification translations safely
    translations = notification.get(
        "translations",
        {}
    )

    if not isinstance(translations, dict):
        translations = {}

    selected_translation = translations.get(
        language,
        {}
    )

    if not isinstance(selected_translation, dict):
        selected_translation = {}

    # Get selected language title and message
    title = selected_translation.get("title")
    message = selected_translation.get("message")

    # Only English can use old top-level fields
    if language == "en":

        title = (
            title
            or notification.get("title")
        )

        message = (
            message
            or notification.get("message")
        )

    # Kannada/Hindi use localized fallback
    # instead of English when translation is missing
    title = (
        title
        or fallback_text[language]["title"]
    )

    message = (
        message
        or fallback_text[language]["message"]
    )

    return str(title), str(message)


def translated_notification_category(category):
    category = str(category or "General")

    mapping = {
        "Announcement": "announcement",
        "General": "general"
    }

    key = mapping.get(category)

    if key:
        return tr(key)

    return category


# =========================================================
# NOTIFICATION PAGE
# =========================================================

def show_notifications(db, beneficiary_details):

    st.markdown(
        f'<div class="section-heading">{tr("notifications_heading")}</div>',
        unsafe_allow_html=True
    )

    try:
        notifications = load_my_notifications(
            db,
            beneficiary_details
        )

    except Exception as error:
        st.error(f"{tr('notification_error')}: {error}")
        return

    unread_notifications = [
        item for item in notifications
        if not item.get("is_read", False)
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        tr("total_notifications"),
        len(notifications)
    )

    col2.metric(
        tr("unread"),
        len(unread_notifications)
    )

    col3.metric(
        tr("read"),
        len(notifications) - len(unread_notifications)
    )

    st.write("")

    filter_col, action_col = st.columns([3, 1])

    with filter_col:
        selected_filter = st.radio(
            tr("show_notifications"),
            [tr("all"), tr("unread")],
            horizontal=True,
            label_visibility="collapsed",
            key="notification_filter"
        )

    with action_col:
        if unread_notifications:
            if st.button(
                tr("mark_all_read"),
                use_container_width=True
            ):
                try:
                    mark_all_notifications_read(
                        db,
                        notifications
                    )

                    st.success(tr("read_marked"))
                    st.rerun()

                except Exception as error:
                    st.error(
                        f"{tr('notification_update_error')}: {error}"
                    )

    if selected_filter == tr("unread"):
        displayed_notifications = unread_notifications
    else:
        displayed_notifications = notifications

    st.divider()

    if not displayed_notifications:
        st.info(tr("no_notifications"))
        return

    for notification in displayed_notifications:

        is_read = notification.get("is_read", False)

        # Get title and message in selected language.
        title, message = get_translated_notification(
            notification
        )

        created_at = format_notification_time(
            notification.get("created_at")
        )

        category = translated_notification_category(
            notification.get("category", "General")
        )

        with st.container(border=True):

            info_col, time_col, status_col = st.columns([5, 2, 1])

            with info_col:
                st.markdown(
                    f"**{'📢' if notification.get('category') == 'Announcement' else '🔔'} {title}**"
                )

                st.write(message)

                st.caption(
                    f"{tr('category_label')}: {category}"
                )

            with time_col:
                st.caption(tr("date_time"))
                st.write(created_at)

            with status_col:
                if is_read:
                    st.caption(f"✓ {tr('read')}")
                else:
                    st.success(tr("new"))

            if not is_read:
                if st.button(
                    tr("mark_read"),
                    key=f"read_{notification['document_id']}"
                ):
                    try:
                        mark_notification_read(
                            db,
                            notification["document_id"]
                        )

                        st.rerun()

                    except Exception as error:
                        st.error(
                            f"{tr('notification_read_error')}: {error}"
                        )


# =========================================================
# LIVE STOCK
# =========================================================

def format_stock_timestamp(value):
    if not value:
        return tr("not_available")

    if hasattr(value, "strftime"):
        return value.strftime("%d-%m-%Y | %I:%M %p")

    try:
        parsed = datetime.fromisoformat(
            str(value).replace("Z", "+00:00")
        )

        return parsed.strftime("%d-%m-%Y | %I:%M %p")

    except (ValueError, TypeError):
        return str(value)


def show_live_stock_content(db):

    st.markdown(
        f'<div class="section-heading">{tr("stock_heading")}</div>',
        unsafe_allow_html=True
    )

    try:
        stock_ref = (
            db.collection(STOCK_COLLECTION)
            .document(STOCK_DOCUMENT)
        )

        stock_snapshot = stock_ref.get()

        if not stock_snapshot.exists:
            st.info(tr("stock_not_updated"))
            return

        stock_document = stock_snapshot.to_dict() or {}

        stock_items = stock_document.get("total_stock", {})

        if not isinstance(stock_items, dict):
            stock_items = {}

        items = [
            ("rice", "Rice", tr("kg")),
            ("ragi", "Ragi", tr("kg")),
            ("wheat", "Wheat", tr("kg")),
            ("pulses", "Pulses / Dal", tr("packets")),
            ("soap", "Soap", tr("pieces")),
            ("oil", "Cooking Oil", tr("packets"))
        ]

        columns = st.columns(3)

        for index, (
            translation_key,
            firebase_key,
            unit
        ) in enumerate(items):

            quantity = stock_items.get(firebase_key, 0)

            try:
                quantity = float(quantity)
            except (ValueError, TypeError):
                quantity = 0

            quantity_text = (
                str(int(quantity))
                if quantity.is_integer()
                else f"{quantity:g}"
            )

            with columns[index % 3]:
                st.metric(
                    label=tr(translation_key),
                    value=f"{quantity_text} {unit}"
                )

        st.divider()

        st.caption(
            f"{tr('last_updated')}: "
            f"{format_stock_timestamp(stock_document.get('updated_at'))}"
        )

        st.success(tr("stock_synced"))
        st.caption(tr("stock_refresh"))

    except Exception as error:
        st.error(f"{tr('stock_error')}: {error}")


def show_live_stock(db):

    if hasattr(st, "fragment"):

        @st.fragment(run_every="2s")
        def live_stock_fragment():
            show_live_stock_content(db)

        live_stock_fragment()

    else:
        show_live_stock_content(db)

        if st.button(tr("refresh_stock")):
            st.rerun()


# =========================================================
# DASHBOARD HOME
# =========================================================

def show_home(beneficiary_details, schedules, bookings):

    st.markdown(
        f'<div class="section-heading">{tr("dashboard")}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"### {tr('welcome')}, {beneficiary_details['name']}!"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.write(
            f"**{tr('category')}:** "
            f"{translated_category(beneficiary_details['category'])}"
        )

    with col2:
        st.write(
            f"**{tr('bpl_number')}:** "
            f"{beneficiary_details['bpl_number']}"
        )

    my_bookings = get_my_bookings(
        bookings,
        beneficiary_details
    )

    active_bookings = [
        item for item in my_bookings
        if item.get("status") in [
            "Booked", "Waiting", "Serving"
        ]
    ]

    unique_dates = {
        get_schedule_date(schedule)
        for schedule in schedules
        if get_schedule_date(schedule) is not None
    }

    col1, col2, col3 = st.columns(3)

    col1.metric(tr("available_schedules"), len(unique_dates))
    col2.metric(tr("my_bookings"), len(my_bookings))
    col3.metric(tr("active_tickets"), len(active_bookings))

    st.divider()

    st.subheader(tr("schedule_heading"))

    if not schedules:
        st.info(tr("no_schedule"))
        return

    schedules_by_date = {}

    for schedule in schedules:
        schedule_date = get_schedule_date(schedule)

        if schedule_date is None:
            continue

        schedules_by_date.setdefault(
            schedule_date, []
        ).append(schedule)

    for schedule_date in sorted(schedules_by_date.keys()):

        date_schedules = schedules_by_date[schedule_date]
        date_schedules.sort(key=schedule_sort_key)

        st.markdown(
            f"### 📅 {format_date(schedule_date)}"
        )

        for schedule in date_schedules:

            with st.container(border=True):

                info_col, session_col, slots_col = st.columns([3, 2, 1])

                with info_col:
                    st.markdown(
                        f"**{schedule.get('day', 'Distribution Day')}**"
                    )

                    st.write(
                        f"📅 {format_date(schedule.get('date', ''))}"
                    )

                with session_col:
                    st.write(
                        f"🕒 {translated_session(schedule.get('session', ''))}"
                    )

                    st.caption(
                        f"{schedule.get('start_time', '')} - "
                        f"{schedule.get('end_time', '')}"
                    )

                with slots_col:
                    st.metric(
                        tr("total_slots"),
                        schedule.get(
                            "total_slots",
                            len(schedule.get("slots", []))
                        )
                    )


# =========================================================
# BOOK TOKEN PAGE
# =========================================================

def show_booking_page(
    db,
    beneficiary_details,
    schedules,
    bookings
):

    st.markdown(
        f'<div class="section-heading">{tr("book_heading")}</div>',
        unsafe_allow_html=True
    )

    eligible_schedules = get_eligible_schedules(
        schedules,
        beneficiary_details["category"]
    )

    if not eligible_schedules:
        st.warning(tr("no_schedule"))
        return

    my_bookings = get_my_bookings(
        bookings,
        beneficiary_details
    )

    active_bookings = [
        item for item in my_bookings
        if item.get("status") in [
            "Booked", "Waiting", "Serving"
        ]
    ]

    if active_bookings:
        st.warning(tr("active_booking"))
        return

    schedule_options = {}

    for schedule in eligible_schedules:
        label = (
            f"{schedule.get('day', '')} | "
            f"{format_date(schedule.get('date', ''))} | "
            f"{translated_session(schedule.get('session', ''))} | "
            f"{schedule.get('start_time', '')} - "
            f"{schedule.get('end_time', '')}"
        )

        schedule_options[label] = schedule

    selected_schedule_label = st.selectbox(
        tr("select_schedule"),
        list(schedule_options.keys())
    )

    selected_schedule = schedule_options[selected_schedule_label]

    slot_duration = selected_schedule.get("slot_duration", 10)

    st.info(
        f"{tr('your_category')}: "
        f"{translated_category(beneficiary_details['category'])} | "
        f"{tr('slot_duration')}: "
        f"{slot_duration} {tr('minutes')}"
    )

    all_slots = get_schedule_slots(selected_schedule)

    schedule_id = selected_schedule.get(
        "schedule_id",
        selected_schedule.get("document_id", "")
    )

    booked_slots = get_booked_slot_keys(
        bookings,
        beneficiary_details["shop_id"]
    )

    available_slots = [
        slot for slot in all_slots
        if (str(schedule_id), str(slot)) not in booked_slots
    ]

    if not available_slots:
        st.error(tr("all_booked"))
        return

    selected_slot = st.selectbox(
        tr("select_slot"),
        available_slots
    )

    st.divider()

    st.subheader(tr("ration_selection"))
    st.write(tr("choose_two"))

    selected_items = st.multiselect(
        tr("paid_items"),
        options=PAID_ITEMS,
        max_selections=2,
        format_func=translated_item
    )

    st.markdown(f"**{tr('free_items')}**")

    free_col1, free_col2 = st.columns(2)

    with free_col1:
        st.success(tr("rice_free"))

    with free_col2:
        st.success(tr("ragi_free"))

    st.metric(tr("total"), f"₹{TOTAL_RATION_AMOUNT}")

    if len(selected_items) != 2:
        st.info(tr("select_two_error"))

    if st.button(
        tr("book_button"),
        type="primary",
        use_container_width=True,
        disabled=(len(selected_items) != 2)
    ):
        try:
            booking = create_booking(
                db,
                beneficiary_details,
                selected_schedule,
                selected_slot,
                selected_items,
                bookings
            )

            st.success(tr("success"))
            st.balloons()

            st.markdown(
                f"""
                ### 🎟️ {tr('token')}: {booking['token']}

                **{tr('date')}:** {format_date(booking['schedule_date'])}

                **{tr('session')}:** {translated_session(booking['session'])}

                **{tr('time')}:** {booking['slot_time']}

                **{tr('items')}:** {', '.join(translated_item(i) for i in booking['items'])}

                **{tr('total')}:** ₹{booking['total_amount']}

                **{tr('status')}:** {translated_status('Booked')}
                """
            )

            st.rerun()

        except Exception as error:
            st.error(f"{tr('booking_failed')}: {error}")


# =========================================================
# MY TICKET PAGE
# =========================================================

def show_my_ticket(
    db,
    beneficiary_details,
    bookings
):

    st.markdown(
        f'<div class="section-heading">{tr("my_ticket")}</div>',
        unsafe_allow_html=True
    )

    my_bookings = get_my_bookings(
        bookings,
        beneficiary_details
    )

    if not my_bookings:
        st.info(tr("no_ticket"))
        return

    for booking in my_bookings:

        with st.container(border=True):

            top_col, status_col = st.columns([4, 1])

            with top_col:
                st.markdown(
                    f"### 🎟️ {tr('token')}: "
                    f"{booking.get('token', 'N/A')}"
                )

            with status_col:
                st.write(
                    f"**{translated_status(booking.get('status', 'Booked'))}**"
                )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.caption(tr("date"))

                st.write(
                    format_date(
                        booking.get(
                            "schedule_date",
                            booking.get("booking_date", "")
                        )
                    )
                )

            with col2:
                st.caption(tr("session"))

                st.write(
                    translated_session(booking.get("session", ""))
                )

            with col3:
                st.caption(tr("time"))
                st.write(booking.get("slot_time", ""))

            translated_items = [
                translated_item(item)
                for item in booking.get("items", [])
            ]

            st.write(
                f"**{tr('items')}:** "
                f"{', '.join(translated_items)}"
            )

            st.write(
                f"**{tr('amount')}:** "
                f"₹{booking.get('total_amount', 100)}"
            )

            status = booking.get("status", "Booked")

            if status == "Booked":

                booking_date = get_schedule_date({
                    "date": booking.get(
                        "schedule_date",
                        booking.get("booking_date", "")
                    )
                })

                if booking_date == date.today():

                    if st.button(
                        f"📍 {tr('checkin')}",
                        key=f"checkin_{booking['document_id']}",
                        use_container_width=True
                    ):
                        try:
                            check_in_beneficiary(
                                db,
                                booking,
                                beneficiary_details
                            )

                            st.success(tr("checkin_success"))
                            st.rerun()

                        except Exception as error:
                            st.error(
                                f"{tr('checkin_failed')}: {error}"
                            )

                else:
                    st.info(tr("checkin_date"))

            elif status == "Waiting":
                st.info(tr("waiting_message"))

            elif status == "Serving":
                st.success(tr("serving_message"))

            elif status == "Completed":
                st.success(tr("completed_message"))

            elif status == "Missed":
                st.warning(tr("missed_message"))

            elif status == "Cancelled":
                st.error(tr("cancelled_message"))


# =========================================================
# MY PROFILE
# =========================================================

def show_profile(beneficiary_details):

    st.markdown(
        f'<div class="section-heading">{tr("profile_heading")}</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:
            st.write(
                f"**{tr('name')}:** "
                f"{beneficiary_details['name']}"
            )

            st.write(
                f"**{tr('bpl_number')}:** "
                f"{beneficiary_details['bpl_number']}"
            )

            st.write(
                f"**{tr('beneficiary_id')}:** "
                f"{beneficiary_details['beneficiary_id']}"
            )

        with col2:
            st.write(
                f"**{tr('category')}:** "
                f"{translated_category(beneficiary_details['category'])}"
            )

            st.write(
                f"**{tr('shop_id')}:** "
                f"{beneficiary_details['shop_id']}"
            )


# =========================================================
# LOGOUT
# =========================================================

def beneficiary_logout():

    keys_to_clear = [
        "beneficiary",
        "beneficiary_data",
        "beneficiary_details",
        "beneficiary_logged_in",
        "beneficiary_id",
        "beneficiary_name",
        "bpl_number",
        "current_beneficiary",
        "logged_in",
        "user",
        "beneficiary_navigation",
        "beneficiary_language_selector",
        "notification_filter"
    ]

    for key in keys_to_clear:
        st.session_state.pop(key, None)

    st.session_state["beneficiary_logged_in"] = False
    st.session_state["show_beneficiary_login"] = True

    st.rerun()


# =========================================================
# MAIN BENEFICIARY DASHBOARD
# =========================================================

def show_beneficiary_dashboard(beneficiary):

    apply_beneficiary_design()

    if not isinstance(beneficiary, dict):
        st.error(tr("missing_beneficiary"))
        return

    beneficiary_details = get_beneficiary_details(beneficiary)

    if not beneficiary_details["bpl_number"]:
        st.error(tr("missing_bpl"))
        return

    if not beneficiary_details["name"]:
        st.error(tr("missing_name"))
        return

    # -----------------------------------------------------
    # FIREBASE CONNECTION
    # -----------------------------------------------------

    try:
        db = initialize_firebase()

        if db is None:
            st.error(tr("firebase_failed"))
            return

    except Exception as error:
        st.error(f"{tr('database_error')}: {error}")
        return

    # -----------------------------------------------------
    # LOAD DATA
    # -----------------------------------------------------

    try:
        schedules = load_published_schedules(db)
        bookings = load_all_bookings(db)

        notifications = load_my_notifications(
            db,
            beneficiary_details
        )

    except Exception as error:
        st.error(f"{tr('dashboard_error')}: {error}")
        return

    unread_count = sum(
        1 for item in notifications
        if not item.get("is_read", False)
    )

    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    st.markdown(
        f"""
        <div class="main-header">
            <h1>🌾 SmartRation AI</h1>
            <p>{tr('app_subtitle')}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------------------------
    # LANGUAGE SELECTOR AND LOGOUT
    # -----------------------------------------------------

    utility_col, language_col, logout_col = st.columns([5, 2, 1])

    with utility_col:
        st.markdown(
            f"**{tr('welcome')}, {beneficiary_details['name']}**"
        )

        st.caption(
            translated_category(beneficiary_details["category"])
        )

    with language_col:

        language_options = {
            "English": "en",
            "ಕನ್ನಡ": "kn",
            "हिन्दी": "hi"
        }

        current_language = st.session_state.get(
            "beneficiary_language",
            "en"
        )

        selected_language = st.selectbox(
            tr("language"),
            list(language_options.keys()),
            index=(
                list(language_options.values()).index(current_language)
                if current_language in language_options.values()
                else 0
            ),
            key="beneficiary_language_selector"
        )

        new_language = language_options[selected_language]

        if new_language != current_language:
            st.session_state["beneficiary_language"] = new_language

            st.session_state.pop(
                "beneficiary_navigation",
                None
            )

            st.rerun()

    with logout_col:
        st.write("")

        if st.button(
            tr("logout"),
            use_container_width=True
        ):
            beneficiary_logout()

    st.divider()

    # -----------------------------------------------------
    # HORIZONTAL NAVIGATION
    # -----------------------------------------------------

    page_labels = {
        "dashboard": tr("dashboard"),
        "stock": tr("stock"),
        "book": tr("book"),
        "ticket": tr("ticket"),
        "notifications": f"{tr('notifications')} ({unread_count})",
        "profile": tr("profile")
    }

    page_keys = list(page_labels.keys())

    selected_page = st.radio(
        "Main Navigation",
        options=page_keys,
        format_func=lambda key: page_labels[key],
        horizontal=True,
        label_visibility="collapsed",
        key="beneficiary_navigation"
    )

    st.divider()

    # -----------------------------------------------------
    # FILTER SCHEDULES FOR BENEFICIARY
    # -----------------------------------------------------

    eligible_schedules = get_eligible_schedules(
        schedules,
        beneficiary_details["category"]
    )

    # -----------------------------------------------------
    # PAGE ROUTING
    # -----------------------------------------------------

    if selected_page == "dashboard":
        show_home(
            beneficiary_details,
            eligible_schedules,
            bookings
        )

    elif selected_page == "stock":
        show_live_stock(db)

    elif selected_page == "book":
        show_booking_page(
            db,
            beneficiary_details,
            schedules,
            bookings
        )

    elif selected_page == "ticket":
        show_my_ticket(
            db,
            beneficiary_details,
            bookings
        )

    elif selected_page == "notifications":
        show_notifications(
            db,
            beneficiary_details
        )

    elif selected_page == "profile":
        show_profile(beneficiary_details)
