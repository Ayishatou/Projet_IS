from fpdf import FPDF
import os

class InvoicePDF:
    
    def generate_pdf(self, invoice_data, output_folder="/app/output"):
        """
        Génère un fichier PDF à partir d'un dictionnaire de données de facture.
        """
        # Création du dossier si inexistant
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        pdf = FPDF()
        pdf.add_page()
        
        # En-tête
        pdf.set_font("helvetica", "B", 20)
        pdf.cell(0, 10, "TECH SOLUTIONS - FACTURE", align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(10)

        # Détails
        pdf.set_font("helvetica", "", 12)
        
        # Extraction des données (gestion sécurisée)
        invoice_id = invoice_data.get("id", "UNKNOWN")
        client_id = invoice_data.get("clientId", "UNKNOWN")
        amount = invoice_data.get("amount", "0.00")
        desc = invoice_data.get("description", "N/A")
        status = invoice_data.get("status", "N/A")

        # Écriture dans le PDF
        pdf.cell(0, 10, f"Facture N° : {invoice_id}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 10, f"Client ID  : {client_id}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 10, f"Date       : {invoice_data.get('dateEmission', 'N/A')}", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
        
        pdf.set_font("helvetica", "B", 12)
        pdf.cell(0, 10, f"Montant    : {amount} FCFA", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 10, f"Statut     : {status}", new_x="LMARGIN", new_y="NEXT")
        
        pdf.ln(10)
        pdf.set_font("helvetica", "I", 10)
        pdf.multi_cell(0, 10, f"Description : {desc}")

        # Sauvegarde
        filename = f"Invoice_{invoice_id}.pdf"
        filepath = os.path.join(output_folder, filename)
        pdf.output(filepath)
        
        print(f"PDF généré avec succès : {filepath}")
        return filepath