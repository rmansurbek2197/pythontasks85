class VisaTracker:
    def __init__(self):
        self.visa_documents = []

    def add_visa_document(self, document_id, applicant_name, visa_type, application_date, status):
        self.visa_documents.append({
            'document_id': document_id,
            'applicant_name': applicant_name,
            'visa_type': visa_type,
            'application_date': application_date,
            'status': status
        })

    def update_visa_status(self, document_id, new_status):
        for document in self.visa_documents:
            if document['document_id'] == document_id:
                document['status'] = new_status

    def get_visa_status(self, document_id):
        for document in self.visa_documents:
            if document['document_id'] == document_id:
                return document['status']

    def delete_visa_document(self, document_id):
        self.visa_documents = [document for document in self.visa_documents if document['document_id'] != document_id]

def main():
    tracker = VisaTracker()
    while True:
        print("1. Qo'shish")
        print("2. Yangilash")
        print("3. Ko'rish")
        print("4. O'chirish")
        print("5. Chiqish")
        choice = input("Tanlang: ")
        if choice == '1':
            document_id = input("Hujjat ID: ")
            applicant_name = input("Aris nomi: ")
            visa_type = input("Viza turi: ")
            application_date = input("Ariza sana: ")
            status = input("Holati: ")
            tracker.add_visa_document(document_id, applicant_name, visa_type, application_date, status)
        elif choice == '2':
            document_id = input("Hujjat ID: ")
            new_status = input("Yangi holati: ")
            tracker.update_visa_status(document_id, new_status)
        elif choice == '3':
            document_id = input("Hujjat ID: ")
            print(tracker.get_visa_status(document_id))
        elif choice == '4':
            document_id = input("Hujjat ID: ")
            tracker.delete_visa_document(document_id)
        elif choice == '5':
            break
        else:
            print("Noto'g'ri tanlov")

if __name__ == "__main__":
    main()