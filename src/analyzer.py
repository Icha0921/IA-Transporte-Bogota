import spacy

# Carga del modelo en español
try:
    nlp = spacy.load('es_core_news_sm')
except:
    import os
    os.system("python -m spacy download es_core_news_sm")
    nlp = spacy.load('es_core_news_sm')

def analyze_data(data):
    """
    Analiza una lista de textos y extrae entidades geográficas de Bogotá.
    """
    issues = {}
    for text in data:
        doc = nlp(text)
        # Extraemos entidades de localización (LOC)
        # Convertimos a Título para evitar duplicados por minúsculas
        locations = [ent.text.strip().title() for ent in doc.ents if ent.label_ == 'LOC']
        
        for loc in locations:
            # Filtro básico: solo contar si la entidad tiene más de 3 letras
            if len(loc) > 3:
                issues[loc] = issues.get(loc, 0) + 1
    return issues