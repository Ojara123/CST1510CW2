class CyberIncident:
    def __init__(self, category, severity, reported, resolved):
        self.category = category
        self.severity = severity
        self.reported = reported
        self.resolved = resolved


class ITTicket:
    def __init__(self, staff, status, open_date, close_date):
        self.staff = staff
        self.status = status
        self.open_date = open_date
        self.close_date = close_date
