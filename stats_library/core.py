import datetime
from abc import ABC, abstractmethod

class JournalCalculs:
    """
    Singleton class to log all calculations performed.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(JournalCalculs, cls).__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def enregistrer(self, methode, resultat):
        log_entry = {
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "methode": methode,
            "resultat": resultat
        }
        self.logs.append(log_entry)

    def consulter(self):
        return self.logs

class MethodeStatistique(ABC):
    """
    Abstract base class for statistical strategies.
    """
    @abstractmethod
    def calculer(self, donnees):
        pass
