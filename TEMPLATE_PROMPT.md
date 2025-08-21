# 🚀 TEMPLATE PROMPT: Creazione Microservizio di Analisi Completa

## 📋 DESCRIZIONE ULTRA-DETTAGLIATA del Website Analyzer API

### 🎯 **PROMPT TEMPLATE PER ASSISTENTE AI:**

---

**Crea un microservizio FastAPI completo per l'analisi di [DOMINIO_TARGET] seguendo esattamente questa architettura:**

## 🏗️ **ARCHITETTURA CORE**

### **Struttura Directory (OBBLIGATORIA):**
```
[nome-servizio]-api/
├── app/
│   ├── __init__.py
│   ├── main.py                     # FastAPI application + middleware + routing
│   ├── config.py                   # Pydantic Settings + env variables
│   ├── api/
│   │   ├── __init__.py
│   │   └── [nome_servizio].py      # Endpoint FastAPI + autenticazione
│   ├── services/
│   │   ├── __init__.py
│   │   └── [nome_servizio].py      # Business logic core
│   ├── models/
│   │   ├── __init__.py
│   │   └── __init__.py             # Pydantic models (Request/Response)
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py               # Structured logging
│   │   ├── retry.py                # Retry mechanism + decorators
│   │   └── http_client.py          # HTTP client optimized
│   └── security/
│       ├── __init__.py
│       └── api_key.py              # API Key authentication
├── requirements.txt                # Dependencies precise versions
├── .env.example                    # Template configuration
├── .env                           # Actual configuration (git-ignored)
├── Dockerfile                     # Container definition
├── docker-compose.yml            # Local development
└── README.md                      # Documentazione completa
```

## 🔧 **SPECIFICHE TECNICHE DETTAGLIATE**

### **1. FastAPI Application (app/main.py):**
- ✅ **Lifespan Manager**: Startup/shutdown logging
- ✅ **CORS Middleware**: Configurazione sicurezza
- ✅ **Exception Handlers**: 404, 500 custom
- ✅ **Router Mounting**: Prefix `/api/v1/[dominio]`
- ✅ **OpenAPI Config**: Docs su `/api/v1/docs`
- ✅ **Root Endpoint**: Service info + uptime
- ✅ **Health Check**: Public `/health` endpoint

### **2. Configurazione (app/config.py):**
- ✅ **Pydantic Settings**: Environment variables
- ✅ **API Configuration**: Host, port, version, title
- ✅ **Security**: API_KEY obbligatoria
- ✅ **CORS Settings**: Origins, methods, headers
- ✅ **Business Config**: Timeout, retry, limits
- ✅ **Logging Config**: Level, format, file options
- ✅ **Validation**: Field validators per sicurezza

### **3. Modelli Dati (app/models/__init__.py):**
- ✅ **Request Model**: Input validation completa
- ✅ **Response Model**: Output strutturato
- ✅ **Business Models**: Entities specifiche dominio
- ✅ **Error Models**: Gestione errori strutturata
- ✅ **Health Model**: Status check response
- ✅ **ConfigDict**: Esempi e validazione Pydantic v2

### **4. Servizio Core (app/services/[nome].py):**
- ✅ **Class-Based Service**: Initialization + patterns
- ✅ **Async Methods**: Performance ottimizzate
- ✅ **Retry Decorators**: Resilienza automatica
- ✅ **Structured Logging**: Debug dettagliato
- ✅ **Pattern Detection**: Algoritmi riconoscimento
- ✅ **Error Handling**: Exception comprehensive
- ✅ **Performance Metrics**: Timing e statistics

### **5. API Endpoints (app/api/[nome].py):**
- ✅ **POST /analyze**: Endpoint principale con auth
- ✅ **GET /health**: Health check senza auth  
- ✅ **GET /status**: Configurazione e metriche
- ✅ **Italian Comments**: Documentazione completa ITA
- ✅ **Response Models**: Type hints complete
- ✅ **Error Responses**: HTTP status appropriati
- ✅ **Logging Integration**: Request/response tracking

### **6. Sicurezza (app/security/api_key.py):**
- ✅ **API Key Dependency**: FastAPI dependency
- ✅ **Header Validation**: X-API-Key required
- ✅ **Structured Logging**: Auth events tracked
- ✅ **HTTPException**: Proper error responses

### **7. Utilities:**

**Logger (app/utils/logger.py):**
- ✅ **Structured Format**: JSON logging
- ✅ **Multiple Handlers**: Console + file options
- ✅ **Environment Config**: Level from settings

**Retry (app/utils/retry.py):**
- ✅ **Decorator Pattern**: @retry_external_calls
- ✅ **Exponential Backoff**: Intelligent delays
- ✅ **Logging Integration**: Retry attempts tracked

**HTTP Client (app/utils/http_client.py):**
- ✅ **httpx Async**: Modern HTTP client
- ✅ **Timeout Config**: Request timeouts
- ✅ **Headers**: User-Agent + custom headers

## 📊 **PATTERN DI IMPLEMENTAZIONE**

### **Core Service Structure:**
```python
class [Nome]Analyzer:
    def __init__(self):
        self.http_client = HTTPClient()
        self.patterns = {
            # Definire pattern specifici dominio
        }
        
    async def analyze_[target](self, request):
        # 1. Validazione input
        # 2. Fetch dati esterni
        # 3. Pattern detection
        # 4. Business logic
        # 5. Aggregazione risultati
        # 6. Return structured response
```

### **API Endpoint Pattern:**
```python
@router.post("/analyze", dependencies=[Depends(verify_api_key)])
async def analyze_[target](request: [Target]Request) -> [Target]Result:
    # 1. Request timing start
    # 2. Structured logging input
    # 3. Try-catch with specific errors
    # 4. Service call
    # 5. Success logging
    # 6. Error handling with HTTP codes
```

## 🎨 **CARATTERISTICHE DISTINTIVE**

### **🇮🇹 Localizzazione Italiana:**
- Tutti commenti in italiano
- Log messages in italiano  
- Error messages comprensibili
- Documentazione italiana

### **⚡ Ottimizzazioni Performance:**
- Istanza globale servizio
- Async/await ovunque
- HTTP client riutilizzabile
- Pattern caching se necessario

### **🔧 Production-Ready:**
- Environment variables
- Structured logging
- Retry mechanisms
- Error handling completo
- Health checks
- Docker support

### **📊 Monitoraggio Avanzato:**
- Request/response timing
- Success/failure rates  
- Configuration visibility
- Runtime metrics
- Structured logs per debugging

## 🎯 **SOSTITUZIONE TEMPLATE**

**Per creare nuovo microservizio, sostituire:**
- `[DOMINIO_TARGET]` → es. "social media", "competitor", "seo"
- `[nome-servizio]` → es. "social-media-analyzer"
- `[nome_servizio]` → es. "social_media_analyzer" 
- `[Nome]Analyzer` → es. "SocialMediaAnalyzer"
- `[Target]Request` → es. "SocialMediaRequest"
- `[Target]Result` → es. "SocialMediaResult"

## 📚 **DEPENDENCIES CORE**

```txt
fastapi==0.104.1
pydantic==2.5.0
pydantic-settings==2.1.0
httpx==0.25.2
uvicorn[standard]==0.24.0
tenacity==8.2.3
beautifulsoup4==4.12.2    # Se parsing HTML
validators==0.22.0        # Se validazione URLs
python-multipart==0.0.6   # Se file uploads
pytest==7.4.3            # Se testing
```

## 🚀 **DEPLOYMENT PATTERN**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8003
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8003"]
```

## 📋 **CHECKLIST COMPLETAMENTO**

### **Fase 1 - Setup Base:**
- [ ] Struttura directory creata
- [ ] Dependencies installate
- [ ] Configuration setup
- [ ] Basic FastAPI app running

### **Fase 2 - Core Implementation:**
- [ ] Pydantic models definiti
- [ ] Service core implementato
- [ ] API endpoints funzionanti
- [ ] Authentication integrata

### **Fase 3 - Production Ready:**
- [ ] Logging strutturato attivo
- [ ] Retry mechanisms testati
- [ ] Error handling completo
- [ ] Health checks funzionanti

### **Fase 4 - Testing & Docs:**
- [ ] Endpoint testati manualmente
- [ ] OpenAPI docs generate
- [ ] README.md completo
- [ ] Docker build funzionante

---

**🎯 RISULTATO ATTESO:**
Microservizio completo, production-ready, con architettura identica al Website Analyzer API ma specializzato per il dominio target specificato.

**⚡ TEMPO STIMATO:** 
- Setup base: 1-2 ore
- Core implementation: 3-4 ore  
- Production ready: 2-3 ore
- Testing & docs: 1-2 ore

**📊 QUALITÀ GARANTITA:**
- Codice pulito e ben documentato
- Architettura scalabile
- Performance ottimizzate
- Sicurezza enterprise-grade
- Monitoraggio completo
