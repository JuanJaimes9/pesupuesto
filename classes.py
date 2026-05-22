class Transaction:
      def __init__(self, kind, amount, category, note=""):
            self._kind = kind
            self._amount = amount
            self._category = category
            self._note = note
            
      def __str__(self):
            return f"{self.kind.title()} | ${self.amount:.2f} | {self.category} | {self.note}"

      @property
      def kind(self):
            return self._kind
            
      @property
      def amount(self):
            return self._amount
            
      @property
      def category(self):
            return self._category
            
      @property
      def note(self):
            return self._note