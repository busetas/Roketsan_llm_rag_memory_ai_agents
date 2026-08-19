# 🚀 ROKETSAN LLM RAG Memory AI Agents

Bu proje, **LEVEL UP AI | ROKETSAN Yapay Zeka Hackathonu – AI Workshop** kapsamında geliştirilmiştir.

Workshop sürecinde **LLM (Large Language Model), RAG (Retrieval-Augmented Generation), Memory ve AI Agent** yapıları kullanılarak yapay zekâ destekli bir uygulama geliştirilmiştir.

Proje; temel bir LLM uygulamasından başlayarak **doküman tabanlı soru-cevap (RAG), konuşma hafızası (Memory) ve tool kullanabilen AI Agent** yapısına doğru ilerleyen bir öğrenme sürecini göstermektedir.

> ⚠️ **Not:** `RKT-MIL-STD-001` dokümanı yalnızca workshop ve eğitim amacıyla oluşturulmuş sentetik bir teknik dokümandır. Gerçek bir MIL-STD standardı değildir ve gerçek sistemlerde kullanılmak üzere tasarlanmamıştır.

---

## 🎯 Projenin Amacı

Bu projenin amacı, bir LLM'in yalnızca kullanıcıdan gelen anlık sorulara cevap vermesi yerine;

- 📚 Sağlanan dokümanlardan bilgi alabilmesi,
- 🔎 RAG yapısı ile ilgili içerikleri bulabilmesi,
- 🧠 Önceki konuşmaları hatırlayabilmesi,
- 🛠️ Tanımlanan araçları (tools) kullanabilmesi,
- 🤖 Kullanıcının isteğine göre uygun aracı seçebilen bir AI Agent olarak çalışabilmesi

gibi yetenekleri bir araya getirmektir.

## 🧩 Kullanılan Teknolojiler

- **Python**
- **Google Gemini API**
- **LangChain**
- **LangGraph**
- **Google Gemini Embeddings**
- **FAISS**
- **LangChain Community**
- **LangChain Text Splitters**
- **Python-dotenv**
- **RAG (Retrieval-Augmented Generation)**
- **LLM (Large Language Model)**
- **AI Agents**
- **Memory / Conversation State**

---

## 📁 Proje Yapısı

| Dosya | Açıklama |
|---|---|
| `main.py` | Temel LLM kullanımını gösteren örnek uygulama |
| `agent.py` | AI Agent, tool kullanımı ve conversation memory yapısının oluşturulduğu dosya |
| `rag.py` | RAG mekanizmasının oluşturulduğu ve dokümanlardan bilgi çekildiği dosya |
| `create_vector_db.py` | Dokümanı parçalayıp embedding oluşturarak FAISS vector database oluşturur |
| `mil_std_document.py` | RAG sisteminde kullanılacak eğitim amaçlı teknik doküman içeriğini içerir |
| `tools.py` | AI Agent tarafından kullanılabilecek araçların tanımlandığı dosya |
| `requirements.txt` | Projenin Python bağımlılıklarını içerir |
| `README.md` | Proje dokümantasyonu |

---

## 🏗️ Proje Mimarisi

Proje temel olarak aşağıdaki yapıyı takip etmektedir:

```text
                    ┌─────────────────┐
                    │      User       │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    AI Agent     │
                    │                 │
                    │ Gemini +        │
                    │ LangGraph       │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
      General Question   MIL-STD RAG     Memory
           Tool              Tool
              │              │
              ▼              ▼
           Gemini        Retriever
                              │
                              ▼
                       FAISS Vector DB
                              │
                              ▼
                      Relevant Context
                              │
                              ▼
                           Gemini
                              │
              ┌───────────────┘
              ▼
           ┌─────────────────┐
           │ Final Response  │
           └─────────────────┘

```
AI Agent, kullanıcının sorusunu değerlendirerek uygun aracı seçmektedir.

Genel sorular → general_question_tool
RKT-MIL-STD-001 ile ilgili teknik sorular → mil_std_rag_tool
Önceki konuşmalardan yararlanılabilecek durumlar → Conversation Memory

## 1️⃣ LLM Pratiği

İlk aşamada Google Gemini API kullanılarak temel bir **LLM uygulaması** oluşturulmuştur.

Python sanal ortamı oluşturulduktan sonra gerekli kütüphaneler kurulmuştur:

```bash
python -m venv .venv
```

Windows üzerinde sanal ortamın aktif edilmesi:

```bash
.venv\Scripts\activate
```

Gerekli paketlerin kurulumu:

```bash
pip install -r requirements.txt
```

Google Gemini API anahtarı `.env` dosyasında tutulmaktadır:

```env
GOOGLE_API_KEY="YOUR_API_KEY"
```

API anahtarı doğrudan kaynak koduna eklenmemiştir.

Temel LLM uygulamasını çalıştırmak için:
```bash
python main.py
```
Bu aşamada Gemini modeline bir sistem prompt'u ve kullanıcı mesajı gönderilerek temel bir soru-cevap uygulaması oluşturulmuştur.

## 2️⃣ RAG (Retrieval-Augmented Generation)

İkinci aşamada **RAG mimarisi** oluşturulmuştur.

RAG yapısında eğitim amaçlı hazırlanan RKT-MIL-STD-001 dokümanı parçalara ayrılarak embedding işlemi uygulanmış ve oluşturulan vektörler FAISS Vector Database içerisinde saklanmıştır.

RAG Akışı

```text
RKT-MIL-STD-001 Document
          ↓
    LangChain Document
          ↓
     Text Splitter
          ↓
        Chunks
          ↓
  Gemini Embeddings
          ↓
    FAISS Vector DB
          ↓
   Similarity Search
          ↓
   Relevant Context
          ↓
        Gemini
          ↓
       Answer
```

Doküman RecursiveCharacterTextSplitter kullanılarak daha küçük parçalara ayrılmıştır.

Embedding işlemi için:
```bash
gemini-embedding-001
```
Oluşturulan embedding'ler FAISS üzerinde saklanmaktadır.

Vector database oluşturmak için:

```bash
python create_vector_db.py
```

RAG uygulamasını çalıştırmak için:

```bash
python rag.py
```
RAG sistemi, kullanıcının sorusuna semantik olarak en yakın doküman parçalarını retriever aracılığıyla bulur ve bu parçaları LLM'e context olarak gönderir.

Bu yapı sayesinde LLM, kullanıcı sorusuyla ilgili bilgileri sağlanan dokümanlardan retrieval yöntemiyle alarak yanıt üretirken bu bilgileri context olarak kullanabilmektedir.

## 3️⃣ Memory

Projenin bir sonraki aşamasında AI Agent'a Memory (hafıza) yeteneği eklenmiştir.

Agent'ın konuşma geçmişini koruyabilmesi için LangGraph InMemorySaver checkpointer yapısı kullanılmıştır.

Memory sayesinde model, konuşmanın önceki bölümlerindeki bilgileri dikkate alarak daha bağlamsal cevaplar üretebilir.

Temel yapı:
```text
User Message
      ↓
Conversation State
      ↓
AI Agent
      ↓
Previous Messages
      ↓
Context-aware Response
```

Conversation state, thread_id üzerinden yönetilerek aynı konuşma içerisindeki önceki mesajların korunması sağlanmaktadır.

ℹ️ InMemorySaver belleği uygulamanın çalışma süresi boyunca verileri RAM üzerinde tutar. Uygulama kapatıldığında bu konuşma geçmişi kalıcı olarak saklanmaz.

## 4️⃣ AI Agent

Son aşamada LLM'in yalnızca cevap üretmesi yerine **araç kullanabilen bir AI Agent** olarak çalışması sağlanmıştır.

Agent yapısında:

- LLM
- Tools
- RAG
- Memory
- LangGraph

bir araya getirilmiştir.

Agent'ın Çalışma Mantığı

```text
User
 ↓
AI Agent
 ↓
Analyze the question
 ↓
Determine the appropriate tool
 ↓
┌──────────────────────────────┐
│                              │
▼                              ▼
General Question Tool      MIL-STD RAG Tool
│                              │
▼                              ▼
Gemini                    Retriever
                               │
                               ▼
                         FAISS Vector DB
                               │
                               ▼
                         Relevant Context
                               │
                               ▼
                            Gemini
└──────────────┬───────────────┘
               ▼
        Final Response
```

Agent ile birlikte LLM, gerektiğinde tanımlanan araçları kullanarak daha karmaşık görevleri gerçekleştirebilecek hale gelmektedir.
Agent tarafından iki temel tool kullanılmaktadır:

🔹 general_question_tool

Genel bilgi, günlük yaşam, yazılım, teknoloji, eğitim ve teknik dokümanla ilgili olmayan diğer sorular için kullanılır.

🔹 mil_std_rag_tool

RKT-MIL-STD-001 teknik dokümanıyla ilgili sorular için kullanılır.

Örneğin:
- Çalışma sıcaklığı
- Depolama sıcaklığı
- Nem dayanımı
- Titreşim testi
- Mekanik şok
- Rakım gereksinimleri
- Güç gereksinimleri
- Test sonrası kabul kriterleri

gibi konularda bu tool kullanılır.

Agent uygulamasını çalıştırmak için:

```bash
python agent.py
```
Çalışma sırasında kullanılan tool terminal üzerinde görüntülenebilmektedir.

## Tool Seçim Mantığı

Agent, kullanıcının sorusunu değerlendirerek uygun tool'u seçmektedir.
Örneğin;
```text
Kullanıcı: "Elektronik kontrol biriminin maksimum çalışma sıcaklığı kaç derecedir?"

                ↓

            AI Agent

                ↓

       MIL-STD konusu mu?
                │
               YES
                ↓
       mil_std_rag_tool
                ↓
          FAISS Search
                ↓
        Relevant Context
                ↓
             Gemini
                ↓
     "Maksimum çalışma sıcaklığı
            +85 °C'dir."
```

Genel bir soru geldiğinde ise:
```text
Kullanıcı: "Python'da liste nasıl oluşturulur?"

                ↓

            AI Agent

                ↓

       MIL-STD konusu mu?
                │
                NO
                ↓
      general_question_tool
                ↓
             Gemini
                ↓
             Answer
```

Bu yapı sayesinde farklı soru türleri için farklı bilgi kaynakları ve işlemler kullanılabilmektedir.

## ⚙️ Kurulum

Projeyi klonlayın:

```bash
git clone <repository-url>
```

Proje klasörüne gidin:

```bash
cd ROKETSAN_llm_rag_memory_ai_agents
```

Sanal ortam oluşturun:

```bash
python -m venv .venv
```

Sanal ortamı aktif edin:

```bash
.venv\Scripts\activate
```

Bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

`.env` dosyası oluşturun:

```env
GOOGLE_API_KEY="YOUR_API_KEY"
```

Ardından ilgili Python dosyasını çalıştırabilirsiniz:

```bash
python main.py
```

## 🔐 Güvenlik

API anahtarları ve gizli bilgiler kaynak koduna eklenmemelidir.

`.env` dosyasının GitHub'a yüklenmemesi için `.gitignore` içerisinde aşağıdaki satır bulunmalıdır:

```text
.env
.venv/
__pycache__/
```

## 🎓 Workshop

Bu proje;

**LEVEL UP AI | ROKETSAN Yapay Zeka Hackathonu – AI Workshop**

kapsamında geliştirilmiştir.

Workshop boyunca temel LLM kullanımından başlayarak;

- LLM
- Prompt Engineering
- Embeddings
- Vector Database
- RAG
- Memory
- Tool Calling
- AI Agents

kavramları üzerinde çalışılmış ve bu teknolojiler tek bir proje içerisinde bir araya getirilmiştir.

---

⭐Bu repository, workshop sürecinde öğrenilen yapay zekâ teknolojilerinin pratik olarak uygulanması amacıyla oluşturulmuştur.

Proje içerisinde Google Gemini, LangChain, LangGraph, FAISS, RAG, Memory ve AI Agent yapıları bir arada kullanılarak doküman tabanlı ve tool kullanabilen bir yapay zekâ ajanı geliştirilmiştir.
