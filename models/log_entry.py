import datetime

class LogEntry:
    def __init__(self, entry_id, title, description, status="OPEN", created_at=None):
        self.entry_id = entry_id
        if created_at is None:
            self.created_at = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        else:
            self.created_at = created_at
        self.title = title
        self.description = description
        self.status = status

    @staticmethod
    def validate(title, description):
        if len(title.strip()) < 4:
            return False, "Pealkiri peab olema vähemalt 4 tähemärki."
        if len(description.strip()) < 10:
            return False, "Kirjeldus peab olema vähemalt 10 tähemärki."
        return True, ""

    @staticmethod
    def validate_import(date_str, title, description, status):
        errors = []
        try:
            datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        except:
            errors.append("Vigane kuupäev")

        if len(title.strip()) < 4:
            errors.append("Pealkiri liiga lühike")
        if len(description.strip()) < 10:
            errors.append("Kirjeldus liiga lühike")
        if status.strip().upper() not in ["OPEN", "DONE"]:
            errors.append(f"Lubamatu staatus: {status}")

        if errors:
            return False, ", ".join(errors)
        return True, ""

    def to_dict(self):
        return {
            "id": self.entry_id,
            "created_at": self.created_at,
            "title": self.title,
            "description": self.description,
            "status": self.status
        }