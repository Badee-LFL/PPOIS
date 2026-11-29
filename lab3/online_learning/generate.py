import os
dummy_classes = {
    "instructor": "Instructor", "admin": "Admin", "module": "Module", "lesson": "Lesson",
    "video_lesson": "VideoLesson", "text_lesson": "TextLesson", "quiz": "Quiz", "question": "Question",
    "answer_option": "AnswerOption", "assignment": "Assignment", "submission": "Submission", "grade": "Grade",
    "certificate": "Certificate", "review": "Review", "rating": "Rating", "discussion": "Discussion",
    "comment": "Comment", "live_session": "LiveSession", "attendance": "Attendance", "subscription": "Subscription",
    "coupon": "Coupon", "refund": "Refund", "platform_model": "Platform", "catalog": "Catalog",
    "category": "Category", "tag": "Tag", "search_engine": "SearchEngine", 
    "recommendation_engine": "RecommendationEngine", "progress_tracker": "ProgressTracker",
    "notification_service": "NotificationService", "email_sender": "EmailSender", 
    "certificate_generator": "CertificateGenerator", "report_generator": "ReportGenerator",
    "analytics": "Analytics", "content_moderator": "ContentModerator", 
    "plagiarism_checker": "PlagiarismChecker", "payment_gateway": "PaymentGateway",
    "refund_service": "RefundService", "instructor_payout": "InstructorPayout",
    "schedule": "Schedule", "time_slot": "TimeSlot", "access_control": "AccessControl",
    "role": "Role", "permission": "Permission", "audit_log": "AuditLog", "support_ticket": "SupportTicket"
}
for filename, classname in dummy_classes.items():
    with open(f"src/models/{filename}.py", "w") as f:
        f.write(f"class {classname}:\n    def __init__(self, name: str):\n        self.name = name\n    def get_name(self):\n        return self.name\n")