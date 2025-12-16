*** Settings ***
Documentation     Automatisation de la génération de factures PDF via API.
Library           RequestsLibrary
Library           Collections
Library           ./libraries/InvoicePDF.py

*** Variables ***
${API_URL}        http://billing-service:8080/api
${OUTPUT_DIR}     /app/output

*** Tasks ***
Generate Invoice PDF For Client
    [Documentation]    Récupère la facture ID 1 et génère un PDF.
    Log    Démarrage du processus RPA...
    
    # 1. Connexion à l'API Billing (Spring Boot)
    Create Session    billing    ${API_URL}
    
    # 2. Récupération de la facture (ID 1 pour l'exemple)
    # Note: Dans un cas réel, on ferait une boucle sur une liste de factures
    ${response}=    GET On Session    billing    /invoices/1    expected_status=any
    
    # Gestion simple si la facture n'existe pas encore (au premier lancement)
    Run Keyword If    ${response.status_code} == 404    Log    Aucune facture trouvée (404). Veuillez créer une facture via l'API d'abord.    WARN
    Run Keyword If    ${response.status_code} == 200    Process Invoice Data    ${response.json()}

*** Keywords ***
Process Invoice Data
    [Arguments]    ${invoice_json}
    Log    Facture récupérée : ${invoice_json}
    
    # 3. Appel de notre librairie Python pour créer le PDF
    ${pdf_path}=    Generate PDF    ${invoice_json}    ${OUTPUT_DIR}
    
    Log    Succès ! Le PDF a été archivé ici : ${pdf_path}