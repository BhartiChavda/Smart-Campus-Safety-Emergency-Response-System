ROLE_ADMIN = 'admin'
ROLE_STUDENT = 'student'
ROLE_SECURITY = 'security'

ROLE_CHOICES = (
    (ROLE_ADMIN, 'Admin'),
    (ROLE_STUDENT, 'Student'),
    (ROLE_SECURITY, 'Security Staff'),
)

OTP_PURPOSE_REGISTRATION = 'registration'
OTP_PURPOSE_RESET = 'reset'

OTP_PURPOSE_CHOICES = (
    (OTP_PURPOSE_REGISTRATION, 'Registration Verification'),
    (OTP_PURPOSE_RESET, 'Password Reset'),
)

BLOOD_GROUPS = (
    ('A+', 'A+'),
    ('A-', 'A-'),
    ('B+', 'B+'),
    ('B-', 'B-'),
    ('AB+', 'AB+'),
    ('AB-', 'AB-'),
    ('O+', 'O+'),
    ('O-', 'O-'),
)
