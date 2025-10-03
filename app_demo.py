# Application de démonstration publique
# Dashboard-Différents-Leaders - Version Publique
# © 2025 Brice96940. Tous droits réservés.

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Différents - Démo",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    """Application de démonstration publique"""
    
    # Header avec protection copyright
    st.markdown("# 📊 Dashboard Différents - Version Démo")
    st.markdown("© 2025 Brice96940. Tous droits réservés.")
    st.markdown("---")
    
    # Avertissement version démo
    st.info("""
    🚀 **Ceci est une version de démonstration publique**
    
    La version complète inclut :
    - 🔐 Authentification sécurisée multi-niveaux
    - 📊 Import Google Sheets + API intégration
    - 🖼️ Traitement d'images avec OCR
    - 📄 Extraction PDF avancée
    - 📈 Analytics et monitoring complets
    - 🔒 Sécurité et protection des données
    
    **Contact**: contact@domain.com pour accès à la version complète
    """)
    
    # Sidebar avec navigation
    st.sidebar.title("🗂️ Navigation")
    page = st.sidebar.selectbox(
        "Choisir une page",
        ["📊 Dashboard Demo", "📁 Import Demo", "📈 Visualisations", "ℹ️ À Propos"]
    )
    
    if page == "📊 Dashboard Demo":
        show_dashboard_demo()
    elif page == "📁 Import Demo":
        show_import_demo()
    elif page == "📈 Visualisations":
        show_viz_demo()
    elif page == "ℹ️ À Propos":
        show_about()

def show_dashboard_demo():
    """Démonstration du dashboard avec données factices"""
    st.header("📊 Dashboard Démonstration")
    
    # Génération de données de démonstration
    @st.cache_data
    def generate_demo_data():
        import random
        dates = pd.date_range('2024-01-01', '2024-12-31', freq='D')
        
        data = []
        for date in dates[:100]:  # 100 premiers jours
            data.append({
                'Date': date,
                'Ventes': random.randint(1000, 5000),
                'Région': random.choice(['Nord', 'Sud', 'Est', 'Ouest']),
                'Produit': random.choice(['Produit A', 'Produit B', 'Produit C']),
                'Client_Type': random.choice(['Entreprise', 'Particulier']),
                'Satisfaction': random.uniform(3.0, 5.0)
            })
        return pd.DataFrame(data)
    
    df = generate_demo_data()
    
    # Métriques principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Ventes", f"{df['Ventes'].sum():,}€", "+12.5%")
    
    with col2:
        st.metric("Nombre de transactions", len(df), "+5.2%")
    
    with col3:
        st.metric("Satisfaction moyenne", f"{df['Satisfaction'].mean():.1f}/5", "+0.3")
    
    with col4:
        st.metric("Régions actives", df['Région'].nunique(), "Stable")
    
    # Graphiques
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Évolution des ventes")
        daily_sales = df.groupby('Date')['Ventes'].sum().reset_index()
        fig = px.line(daily_sales, x='Date', y='Ventes', title="Ventes par jour")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🍰 Répartition par région")
        region_sales = df.groupby('Région')['Ventes'].sum().reset_index()
        fig = px.pie(region_sales, values='Ventes', names='Région', title="Ventes par région")
        st.plotly_chart(fig, use_container_width=True)
    
    # Tableau filtrable
    st.subheader("📋 Données détaillées (Échantillon)")
    
    # Filtres
    col1, col2 = st.columns(2)
    with col1:
        regions = st.multiselect("Filtrer par région", df['Région'].unique(), default=df['Région'].unique())
    with col2:
        produits = st.multiselect("Filtrer par produit", df['Produit'].unique(), default=df['Produit'].unique())
    
    filtered_df = df[
        (df['Région'].isin(regions)) & 
        (df['Produit'].isin(produits))
    ]
    
    st.dataframe(filtered_df.head(20), use_container_width=True)
    
    # Note sur les fonctionnalités premium
    st.warning("""
    🔒 **Version complète uniquement**:
    - Import automatique depuis Google Sheets
    - Synchronisation temps réel
    - Alertes et notifications
    - Export PDF/Excel avancé
    - Authentification et partage sécurisé
    """)

def show_import_demo():
    """Démonstration de l'import de fichiers"""
    st.header("📁 Import de Données - Démo")
    
    st.info("Version démo : Import de fichiers CSV/Excel uniquement")
    
    uploaded_file = st.file_uploader(
        "Choisir un fichier", 
        type=['csv', 'xlsx', 'xls'],
        help="Version démo limitée aux CSV et Excel"
    )
    
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.success(f"✅ Fichier chargé : {uploaded_file.name}")
            
            # Aperçu des données
            st.subheader("👀 Aperçu des données")
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Nombre de lignes", len(df))
                st.metric("Nombre de colonnes", len(df.columns))
            
            with col2:
                st.write("**Colonnes disponibles:**")
                st.write(list(df.columns))
            
            # Affichage du tableau
            st.dataframe(df.head(10), use_container_width=True)
            
            # Graphique automatique si possible
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                st.subheader("📊 Visualisation automatique")
                col_to_plot = st.selectbox("Choisir une colonne à visualiser", numeric_cols)
                
                fig = px.histogram(df, x=col_to_plot, title=f"Distribution de {col_to_plot}")
                st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e:
            st.error(f"❌ Erreur lors du chargement : {str(e)}")
    
    # Fonctionnalités premium
    st.markdown("---")
    st.markdown("### 🚀 Version Complète - Fonctionnalités Avancées")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **📄 Import PDF**
        - Extraction de texte avec OCR
        - Reconnaissance de tableaux
        - Support multi-pages
        
        **🖼️ Import Images**
        - OCR avec Tesseract
        - Détection automatique de texte
        - Support PNG, JPG, TIFF
        """)
    
    with col2:
        st.markdown("""
        **📊 Google Sheets**
        - Synchronisation temps réel
        - Authentification OAuth2
        - Import multi-feuilles
        
        **🔗 APIs**
        - Intégration REST
        - Authentification sécurisée
        - Données temps réel
        """)

def show_viz_demo():
    """Démonstration des visualisations"""
    st.header("📈 Visualisations Avancées - Démo")
    
    # Données de démonstration pour les graphiques
    @st.cache_data
    def get_viz_data():
        import random
        dates = pd.date_range('2024-01-01', periods=30)
        
        return pd.DataFrame({
            'Date': dates,
            'Métrique_A': [random.randint(100, 200) for _ in range(30)],
            'Métrique_B': [random.randint(50, 150) for _ in range(30)],
            'Métrique_C': [random.randint(200, 300) for _ in range(30)],
            'Catégorie': [random.choice(['Alpha', 'Beta', 'Gamma']) for _ in range(30)]
        })
    
    df = get_viz_data()
    
    # Types de graphiques
    viz_type = st.selectbox(
        "Type de visualisation",
        ["📈 Courbes temporelles", "📊 Barres comparatives", "🍰 Répartitions", "🗺️ Carte de chaleur"]
    )
    
    if viz_type == "📈 Courbes temporelles":
        st.subheader("Évolution temporelle")
        
        metrics_to_plot = st.multiselect(
            "Choisir les métriques", 
            ['Métrique_A', 'Métrique_B', 'Métrique_C'],
            default=['Métrique_A', 'Métrique_B']
        )
        
        fig = go.Figure()
        colors = ['#FF6B35', '#004E89', '#1A936F']
        
        for i, metric in enumerate(metrics_to_plot):
            fig.add_trace(go.Scatter(
                x=df['Date'], 
                y=df[metric],
                mode='lines+markers',
                name=metric,
                line=dict(color=colors[i % len(colors)])
            ))
        
        fig.update_layout(
            title="Évolution des métriques dans le temps",
            xaxis_title="Date",
            yaxis_title="Valeur"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "📊 Barres comparatives":
        st.subheader("Comparaison par catégorie")
        
        metric = st.selectbox("Choisir une métrique", ['Métrique_A', 'Métrique_B', 'Métrique_C'])
        
        category_avg = df.groupby('Catégorie')[metric].mean().reset_index()
        
        fig = px.bar(category_avg, x='Catégorie', y=metric, 
                     title=f"Moyenne de {metric} par catégorie",
                     color='Catégorie')
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "🍰 Répartitions":
        st.subheader("Distribution des données")
        
        metric = st.selectbox("Choisir une métrique", ['Métrique_A', 'Métrique_B', 'Métrique_C'], key='pie')
        
        # Créer des tranches pour le pie chart
        df['Tranche'] = pd.cut(df[metric], bins=3, labels=['Bas', 'Moyen', 'Élevé'])
        tranche_counts = df['Tranche'].value_counts()
        
        fig = px.pie(values=tranche_counts.values, names=tranche_counts.index,
                     title=f"Distribution de {metric}")
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "🗺️ Carte de chaleur":
        st.subheader("Corrélations entre métriques")
        
        correlation_matrix = df[['Métrique_A', 'Métrique_B', 'Métrique_C']].corr()
        
        fig = px.imshow(correlation_matrix, 
                        text_auto=True, 
                        aspect="auto",
                        title="Matrice de corrélation")
        st.plotly_chart(fig, use_container_width=True)
    
    # Note version complète
    st.info("""
    🚀 **Version complète** : Graphiques interactifs avancés, export haute résolution, 
    tableaux de bord personnalisables, et bien plus !
    """)

def show_about():
    """Page à propos"""
    st.header("ℹ️ À Propos du Dashboard")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 Objectif
        
        Dashboard professionnel pour l'analyse de données multi-sources 
        avec sécurité intégrée et interface mobile-first.
        
        ### 🛠️ Technologies
        
        - **Frontend**: Streamlit + Plotly
        - **Backend**: Python 3.11+ + Pandas
        - **Sécurité**: Authentification multi-niveaux
        - **Cloud**: Streamlit Cloud ready
        
        ### 📱 Compatibilité
        
        - ✅ Desktop (Windows, Mac, Linux)
        - ✅ Mobile (iOS, Android)
        - ✅ Tablette (iPad, Android)
        - ✅ Navigateurs modernes
        """)
    
    with col2:
        st.markdown("""
        ### 🔒 Sécurité
        
        - **Authentification** obligatoire
        - **Rôles** : Admin, User, Read-only
        - **Sessions** sécurisées avec timeout
        - **Analytics** et monitoring
        - **Protection DMCA** et copyright
        
        ### 📊 Fonctionnalités Complètes
        
        - Import Google Sheets, Excel, CSV, PDF, Images
        - OCR et traitement d'images
        - Visualisations interactives
        - Export multi-format
        - Gestion de projets
        - Analytics utilisateur
        """)
    
    st.markdown("---")
    
    # Contact et licence
    st.markdown("""
    ### 📞 Contact
    
    - **Développeur**: Brice96940
    - **GitHub**: https://github.com/Brice96940
    - **Email**: contact@domain.com
    
    ### 📄 Licence
    
    MIT avec restrictions commerciales. Voir [LICENSE](LICENSE) pour détails.
    
    **© 2025 Brice96940. Dashboard-Différents-Leaders. Tous droits réservés.**
    """)

if __name__ == "__main__":
    main()