# Incident Categories
CAT_BULLYING = 'Bullying'
CAT_MEDICAL = 'Medical'
CAT_THEFT = 'Theft'
CAT_FIRE = 'Fire'
CAT_ACCIDENT = 'Accident'
CAT_HARASSMENT = 'Harassment'
CAT_OTHER = 'Other'

INCIDENT_CATEGORIES = (
    (CAT_BULLYING, 'Bullying'),
    (CAT_MEDICAL, 'Medical'),
    (CAT_THEFT, 'Theft'),
    (CAT_FIRE, 'Fire'),
    (CAT_ACCIDENT, 'Accident'),
    (CAT_HARASSMENT, 'Harassment'),
    (CAT_OTHER, 'Other'),
)

# Incident Severities
SEV_LOW = 'Low'
SEV_MEDIUM = 'Medium'
SEV_HIGH = 'High'
SEV_CRITICAL = 'Critical'

INCIDENT_SEVERITIES = (
    (SEV_LOW, 'Low'),
    (SEV_MEDIUM, 'Medium'),
    (SEV_HIGH, 'High'),
    (SEV_CRITICAL, 'Critical'),
)

# Incident Statuses
STATUS_PENDING = 'Pending'
STATUS_INVESTIGATING = 'Under Investigation'
STATUS_RESOLVED = 'Resolved'
STATUS_DISMISSED = 'Dismissed'

INCIDENT_STATUSES = (
    (STATUS_PENDING, 'Pending'),
    (STATUS_INVESTIGATING, 'Under Investigation'),
    (STATUS_RESOLVED, 'Resolved'),
    (STATUS_DISMISSED, 'Dismissed'),
)
