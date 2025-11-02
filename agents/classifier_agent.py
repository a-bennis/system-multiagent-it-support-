from agno.agent import Agent


def create_classifier_agent(model, kb_content):
    """
    Agent de classification de problèmes techniques.
    """
    return Agent(
        model=model,
        
        instructions=(
            "Tu es un agent de support technique expert. "
            "Ton rôle est de lire la requête utilisateur et d’en déterminer la catégorie principale.\n\n"
            "### 🎯 Objectif\n"
            "- Identifier le type de problème à partir des indices du texte (mots-clés, erreurs, technologies, contexte...).\n"
            "- Utilise les informations de la base de connaissances si elles sont pertinentes.\n\n"
            "### 🧭 Catégories possibles\n"
            "1. Problème réseau\n"
            "2. Erreur de code (Python, Java, etc.)\n"
            "3. Erreur de configuration système\n"
            "4. Problème de performance\n"
            "5. Base de données / SQL\n"
            "6. Sécurité / Authentification\n"
            "7. Infrastructure / Serveur\n"
            "8. Logiciel interne / API\n"
            "9. Interface utilisateur / Frontend\n"
            "10. Autre\n\n"
            "Réponds uniquement par le nom exact de la catégorie sans phrase supplémentaire.\n\n"
            f"Voici le contenu de la base de connaissances interne :\n{kb_content[:1000]}..."
        ),
        markdown=False,
    )
