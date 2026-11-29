# Lab 3: Online Learning Platform

Large-scale OOP model for an Online Learning Platform demonstrating encapsulation, associations, custom exceptions, and domain logic across 51 classes.

## Architecture Overview
- **Core:** `User`, `Student`, `Instructor`, `Course`, `Enrollment`
- **Content:** `Module`, `Lesson`, `Quiz`, `Assignment`, `Certificate`
- **Logistics:** `Payment`, `Subscription`, `Coupon`, `Refund`
- **Analytics:** `Analytics`, `ProgressTracker`, `RecommendationEngine`
- **Exceptions:** 13 custom exceptions.

## Class Blueprint

### 1. Main System
| Class | Fields | Methods | Associations |
|---|---|---|---|
| User | 4 | 1 | — |
| Student | 3 | 2 | Course, Enrollment |
| Instructor | 5 | 2 | Course |
| Admin | 2 | 2 | — |
| Course | 8 | 3 | Instructor, Module |
| Enrollment | 4 | 2 | Student, Course |

### 2. Content & Lessons
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Module | 3 | 2 | Course, Lesson |
| Lesson | 4 | 1 | Module |
| VideoLesson | 3 | 1 | Lesson |
| TextLesson | 3 | 1 | Lesson |
| Quiz | 4 | 2 | Lesson |
| Question | 4 | 2 | Quiz |
| AnswerOption | 2 | 1 | Question |
| Assignment | 4 | 1 | — |
| Submission | 5 | 2 | Assignment, Student |
| Grade | 3 | 1 | Submission |

### 3. Certificates & Reviews
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Certificate | 4 | 1 | Student, Course |
| Review | 5 | 1 | Course, Student |
| Rating | 1 | 1 | Review |
| Discussion | 4 | 1 | Course, User |
| Comment | 4 | 1 | Discussion, User |

### 4. Finance & Access
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Payment | 3 | 1 | Enrollment |
| Subscription | 3 | 1 | Student |
| Coupon | 3 | 1 | Payment |
| Refund | 3 | 1 | Payment |
| AccessControl | 2 | 2 | User, Course |
| Role | 2 | 0 | — |
| Permission | 2 | 0 | — |

### 5. Utilities & Services
| Class | Fields | Methods | Associations |
|---|---|---|---|
| Platform | 4 | 2 | — |
| Catalog | 2 | 1 | Course |
| Category | 2 | 1 | Catalog |
| Tag | 1 | 1 | Course |
| SearchEngine | 1 | 2 | — |
| RecommendationEngine | 2 | 2 | Student, Course |
| ProgressTracker | 2 | 2 | Enrollment |
| NotificationService | 1 | 1 | — |
| EmailSender | 1 | 1 | — |
| CertificateGenerator | 1 | 1 | Certificate |
| ReportGenerator | 1 | 1 | — |
| Analytics | 1 | 2 | Platform |
| ContentModerator | 1 | 1 | Review, Comment |
| PlagiarismChecker | 1 | 1 | Submission |
| PaymentGateway | 1 | 1 | — |
| RefundService | 1 | 1 | Refund |
| InstructorPayout | 3 | 1 | Instructor |
| Schedule | 2 | 1 | Instructor |
| TimeSlot | 3 | 1 | Schedule |
| AuditLog | 4 | 0 | — |
| SupportTicket | 4 | 1 | User |

## Custom Exceptions (13)
1. `PlatformException`
2. `CourseNotFoundException`
3. `AlreadyEnrolledException`
4. `PaymentFailedException`
5. `InvalidSubmissionException`
6. `AccessDeniedException`
7. `QuizAlreadyAttemptedException`
8. `InstructorNotApprovedException`
9. `ContentRejectedException`
10. `ScheduleConflictException`
11. `CertificateNotEligibleException`
12. `RefundNotAllowedException`
13. `PlagiarismDetectedException`

## Domain Logic
When a `Student` enrolls in a `Course`, an `Enrollment` object tracks their progress. If they try to enroll again after completing it, an `AlreadyEnrolledException` is raised. Upon 100% progress, they can be issued a `Certificate`.