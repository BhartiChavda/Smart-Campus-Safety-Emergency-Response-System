# Emergency Types
TYPE_MEDICAL = 'Medical'
TYPE_FIRE = 'Fire'
TYPE_BULLYING = 'Bullying'
TYPE_ACCIDENT = 'Accident'
TYPE_HARASSMENT = 'Harassment'
TYPE_SECURITY_THREAT = 'Security Threat'

EMERGENCY_TYPES = (
    (TYPE_MEDICAL, 'Medical'),
    (TYPE_FIRE, 'Fire'),
    (TYPE_BULLYING, 'Bullying'),
    (TYPE_ACCIDENT, 'Accident'),
    (TYPE_HARASSMENT, 'Harassment'),
    (TYPE_SECURITY_THREAT, 'Security Threat'),
)

# Statuses
STATUS_PENDING = 'Pending'
STATUS_ACCEPTED = 'Accepted'
STATUS_ON_THE_WAY = 'On The Way'
STATUS_RESOLVED = 'Resolved'
STATUS_CANCELLED = 'Cancelled'

ALERT_STATUS_CHOICES = (
    (STATUS_PENDING, 'Pending'),
    (STATUS_ACCEPTED, 'Accepted'),
    (STATUS_ON_THE_WAY, 'On The Way'),
    (STATUS_RESOLVED, 'Resolved'),
    (STATUS_CANCELLED, 'Cancelled'),
)
