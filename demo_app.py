import streamlit as st
import os
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.tools.retriever import create_retriever_tool
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

st.set_page_config(page_title="TechCorp Support Agent AI", page_icon="🤖")
st.title("🤖 TechCorp - Agente de Soporte Inteligente")
st.markdown("Demo interactiva reproducible para Stakeholders (Desplegado con LangChain y Groq).")

# Formulario lateral para la API Key de seguridad
with st.sidebar:
    st.header("Configuración")
    api_key = st.text_input("Introduce tu Groq API Key:", type="password", value="gsk_2UGwPtNMLDLPOwfVQJurWGdyb3FY1__")
    st.info("Esta demo utiliza Llama 3.3 y RAG local de FAISS.")

if api_key:
    os.environ["GROQ_API_KEY"] = api_key
    
    # 1. Base de conocimiento RAG local
    @st.cache_resource
    def init_vector_store():
        tech_docs = [
            Document(page_content="Error 'No Internet Connection': Verifique el cable LAN o reinicie el router corporativo manteniendo el botón de apagado por 10 segundos.", metadata={"category": "red"}),
            Document(page_content="Resetear Contraseña de Usuario: Acceda al portal web selfservice.techcorp.es, introduzca su código de empleado de 6 dígitos y complete la verificación por SMS.", metadata={"category": "credenciales"}),
            Document(page_content="Problemas con la Impresora de la Oficina: Asegúrese de activar y estar conectado a la VPN corporativa antes de enviar cualquier documento a la cola de impresión remota.", metadata={"category": "hardware"})
        ]
        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return FAISS.from_documents(tech_docs, embeddings)

    try:
        tech_vs = init_vector_store()
        tech_retriever = tech_vs.as_retriever(search_kwargs={"k": 1})

        tech_support_tool = create_retriever_tool(
            tech_retriever,
            "tech_support_search",
            "Busca soluciones a problemas internos de la empresa como fallos de red, contraseñas e impresoras corporativas."
        )

        # 2. Orquestación del Agente
        llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)
        support_tools = [tech_support_tool]
        
        agent_prompt = ChatPromptTemplate.from_messages([
            ("system", """Eres un ingeniero experto en Soporte Técnico Interno de TechCorp.
            Usa la herramienta 'tech_support_search' una única vez por consulta para extraer datos verdaderos.
            Si la información existe, detén las búsquedas y dale la solución al usuario estructurada en español."""),
            ("placeholder", "{chat_history}"),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])

        support_agent = create_tool_calling_agent(llm, support_tools, agent_prompt)
        support_executor = AgentExecutor(agent=support_agent, tools=support_tools, verbose=True, max_iterations=3)

        # Interfaz de Chat
        user_query = st.text_input("Plantea un incidente al Agente de Soporte:", placeholder="Ej: No me funciona la impresora de la oficina")

        if user_query:
            with st.spinner("El Agente está razonando y consultando la base de conocimiento..."):
                response = support_executor.invoke({"input": user_query, "chat_history": []})
                st.subheader("Respuesta del Agente Técnico:")
                st.write(response["output"])
    except Exception as e:
        st.error(f"Error de inicialización: {e}")
else:
    st.warning("Por favor, introduce una API Key válida en la barra lateral para activar el agente.")