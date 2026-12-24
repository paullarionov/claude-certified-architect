# Claude Certified Architect — Foundations Sertifikası

## Çalışma Kılavuzu (Resmî Sınav Kılavuzu'na Dayalı)

<!-- claude-guides-cta -->
> **Çevrimiçi pratik yapın:** beş Claude sertifikasının tamamı için ücretsiz alıştırma soruları ve süreli sınavlar: [claude-guides.com](https://claude-guides.com/tr/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_tr)

---

## Giriş

**Claude Certified Architect — Foundations** sertifikası, bir uzmanın gerçek dünyadaki Claude tabanlı çözümleri uygularken isabetli ödünleşim kararları verebildiğini doğrular. Sınav; Claude ile üretim uygulamaları geliştirmeye yönelik temel teknolojiler olan Claude Code, Claude Agent SDK, Claude API ve Model Context Protocol (MCP) hakkında temel bilgileri değerlendirir.

Sınav soruları gerçekçi sektör senaryolarına dayanır: müşteri desteği için agentic sistemler (agentic systems) oluşturma, çoklu-ajan (multi-agent) araştırma işlem hatları (pipelines) tasarlama, Claude Code'u CI/CD'ye entegre etme, geliştirici üretkenliği araçları oluşturma ve yapılandırılmamış belgelerden yapılandırılmış veri çıkarma.

---

## Hedef Aday

İdeal aday, Claude ile üretim uygulamaları tasarlayan ve yayına alan bir **çözüm mimarıdır**. Aşağıdaki konularda en az 6 aylık uygulamalı deneyiminiz olmalıdır:

- **Claude Agent SDK** — çoklu-ajan orkestrasyonu (orchestration), alt-ajanlara (subagent) görev devretme, araç entegrasyonu, yaşam döngüsü hook'ları
- **Claude Code** — CLAUDE.md, MCP sunucuları, Skills (Agent Skills), planlama modu (planning mode)
- **Model Context Protocol (MCP)** — backend entegrasyonu için araçlar ve kaynaklar
- **Prompt mühendisliği (prompt engineering)** — JSON şemaları, few-shot örnekler, veri çıkarma şablonları
- **Bağlam pencereleri (context windows)** — uzun belgelerle çalışma, çoklu-ajan bağlam aktarımı
- **CI/CD işlem hatları** — otomatik kod inceleme, test üretimi
- **Eskalasyon (insana yönlendirme) ve güvenilirlik (reliability)** — hata yönetimi (error handling), human-in-the-loop (döngüde insan)

---

## Sınav Formatı

| Parametre | Değer |
|---|---|
| Soru tipi | Çoktan seçmeli (multiple choice) (4 seçenekten 1 doğru) |
| Puanlama | 100–1000 ölçeği, geçme puanı (passing score) **720** |
| Yanlış cevap cezası (guessing penalty) | Yok (her soruyu yanıtlayın!) |
| Senaryolar | Olası 6 senaryodan 4'ü (rastgele seçilir) |

---

## Sınav İçeriği: 5 Alan

| Alan | Ağırlık |
|---|---|
| 1. Ajan mimarisi ve orkestrasyon | **27%** |
| 2. Araç tasarımı ve MCP entegrasyonu | **18%** |
| 3. Claude Code yapılandırması ve iş akışları (workflows) | **20%** |
| 4. Prompt mühendisliği ve yapılandırılmış çıktı (structured output) | **20%** |
| 5. Bağlam yönetimi (context management) ve güvenilirlik | **15%** |

---

## Sınav Senaryoları

### Senaryo 1: Müşteri Destek Ajanı
Claude Agent SDK'yı kullanarak iadeleri, fatura itirazlarını ve hesap sorunlarını ele alan bir ajan geliştirirsiniz. Ajan MCP araçlarını (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`) kullanır. Hedef, uygun eskalasyonla ilk temasta 80%+ çözüm sağlamaktır.

### Senaryo 2: Claude Code ile Kod Üretimi
Geliştirmeyi hızlandırmak için Claude Code'u kullanırsınız: kod üretimi, refactoring, hata ayıklama, dokümantasyon. Bunu özel slash komutları (custom slash commands) ve CLAUDE.md yapılandırmasıyla entegre etmeniz ve planlama modunun ne zaman kullanılacağını anlamanız gerekir.

### Senaryo 3: Çoklu-Ajan Araştırma Sistemi
Bir koordinatör (coordinator) ajan, görevleri özelleşmiş alt-ajanlara devreder: web araştırması, belge analizi, sentez (synthesis) ve rapor üretimi. Sistem, atıflı eksiksiz raporlar üretmelidir.

### Senaryo 4: Geliştirici Üretkenliği Araçları
Ajan, mühendislerin aşina olmadıkları kod tabanlarını keşfetmesine, boilerplate kod üretmesine ve rutin görevleri otomatikleştirmesine yardımcı olur. Yerleşik araçlar (built-in tools) (Read, Write, Bash, Grep, Glob) ve MCP sunucuları kullanılır.

### Senaryo 5: Sürekli Entegrasyon İçin Claude Code
Otomatik kod incelemeleri, test üretimi ve pull request geri bildirimi için Claude Code'u bir CI/CD işlem hattına entegre edin. Prompt'lar, hatalı pozitifleri en aza indirecek şekilde tasarlanmalıdır.

### Senaryo 6: Yapılandırılmış Veri Çıkarma
Sistem, yapılandırılmamış belgelerden bilgi çıkarır, çıktı üzerinde JSON şemalarıyla doğrulama (validation) uygular ve yüksek doğruluk düzeyini korur. Uç durumları doğru şekilde ele almalıdır.

---

# Resmî Dokümantasyon

| Kaynak | URL |
|---|---|
| **Claude API — Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API — Araç Kullanımı** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| **Claude API — Message Batches** | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| **Claude Agent SDK — Genel Bakış** | https://code.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK — Hook'lar** | https://code.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK — Alt-ajanlar** | https://code.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK — Oturumlar** | https://code.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP — Araçlar** | https://modelcontextprotocol.io/specification/2026-07-28/server/tools |
| **MCP — Kaynaklar** | https://modelcontextprotocol.io/specification/2026-07-28/server/resources |
| **MCP — Sunucular** | https://modelcontextprotocol.io/docs/learn/server-concepts |
| **Claude Code — Dokümantasyon** | https://code.claude.com/docs/en/overview |
| **Claude Code — CLAUDE.md ve Bellek** | https://code.claude.com/docs/en/memory |
| **Claude Code — Skills (slash komutları dahil)** | https://code.claude.com/docs/en/skills |
| **Claude Code — Hook'lar** | https://code.claude.com/docs/en/hooks |
| **Claude Code — Alt-ajanlar** | https://code.claude.com/docs/en/sub-agents |
| **Claude Code — MCP Entegrasyonu** | https://code.claude.com/docs/en/mcp |
| **Claude Code — GitHub Actions CI/CD** | https://code.claude.com/docs/en/github-actions |
| **Claude Code — GitLab CI/CD** | https://code.claude.com/docs/en/gitlab-ci-cd |
| **Claude Code — Headless (etkileşimsiz mod)** | https://code.claude.com/docs/en/headless |
| **Prompt Mühendisliği Kılavuzu** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Genişletilmiş Düşünme** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (kod örnekleri)** | https://github.com/anthropics/anthropic-cookbook |

---

# KISIM I: TEORİK TEMELLER

Bu kısım, sınavı başarıyla geçmek için ihtiyaç duyduğunuz tüm teoriyi kapsar. Materyal, sınav alanlarına göre değil teknolojilere ve kavramlara göre düzenlenmiştir; bu da her konuyu daha derinlemesine anlamanıza yardımcı olur.

---

# Bölüm 1: Claude API — Model Etkileşiminin Temelleri

> Dokümantasyon: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Mühendisliği](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 API İstek Yapısı

Claude API, istek-yanıt modelini izler. Claude Messages API'ye yapılan her istek şunları içerir:

```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 1024,
  "system": "You are a helpful assistant.",
  "messages": [
    {"role": "user", "content": "Hi!"},
    {"role": "assistant", "content": "Hello!"},
    {"role": "user", "content": "How are you?"}
  ],
  "tools": [...],
  "tool_choice": {"type": "auto"}
}
```

**Temel alanlar:**
- `model` — model seçimi (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — yanıttaki maksimum token sayısı
- `system` — sistem komutu (system prompt) (model davranışını tanımlar)
- `messages` — konuşma geçmişi (tutarlılığı korumak için **tam geçmişi göndermelisiniz**)
- `tools` — kullanılabilir araçların tanımları
- `tool_choice` — araç seçimi stratejisi

## 1.2 Mesaj Rolleri

`messages` dizisi iki konuşma rolü ile bir talimat rolü kullanır:
- `user` — kullanıcı mesajları; araç sonuçları da dahildir (ayrı bir `tool` rolü olarak değil, `user` rolündeki bir mesaj içinde `tool_result` içerik bloğu olarak gönderilir)
- `assistant` — model yanıtları (geçmiş gönderilirken dahil edilir); araç kullanım istekleri de dahildir (`tool_use` içerik blokları)
- `system` — üst düzey `system` alanı üzerinden (ilk turdan itibaren geçerlidir) ya da `messages` içinde satır arasında `{"role": "system", ...}` olarak (bu noktadan itibaren geçerlidir, belirli yerleştirme kurallarına tabidir — aşağıya bakın) ayarlanabilir

Araç sonuçları `"tool"` rolünde bir mesaj olarak gönderilmez. İçeriğinde bir `tool_result` içerik bloğu bulunan, `user` rolünde bir mesaj olarak gönderilir:

```json
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_01...",
      "content": "..."
    }
  ]
}
```

`system`, yalnızca üst düzey `system` parametresiyle değil, `messages` dizisinde doğrudan bir rol olarak da yer alabilir. Bu, üst düzey `system` alanından gelen önbelleğe alınmış (cached) ön eki geçersiz kılmadan, konuşmanın ortasına talimat eklemek içindir. Bunun belirli yerleştirme kuralları vardır:
- `tool_result` blokları içeren biri dahil bir `user` turundan hemen sonra, ya da sunucu araç kullanımıyla biten bir `assistant` turundan hemen sonra gelmelidir.
- Bir `assistant` turundan önce gelmeli ya da dizinin sonunda yer almalıdır.
- Bir `tool_use` bloğu ile onun `tool_result`'ı arasında yer alamaz — bunu yapmak 400 hatası döndürür.
- Sonraki `system` mesajları (konuşma ortasında eklenenler dahil), sonraki turlar için önceki mesajlara ve üst düzey `system` alanına göre önceliklidir.

**Kritik derecede önemli:** Her API isteğinde **tam konuşma geçmişini** göndermelisiniz. Model, istekler arasında durumu kalıcı olarak saklamaz; her çağrı bağımsızdır.

## 1.3 Yanıttaki `stop_reason` Alanı

Claude API yanıtı, modelin üretimi neden durdurduğunu gösteren `stop_reason` alanını içerir:

| Değer | Açıklama | Eylem |
|---|---|---|
| `"end_turn"` | Model yanıtını tamamladı | Sonucu kullanıcıya gösterin |
| `"tool_use"` | Model bir araç çağırmak istiyor | Aracı yürütün ve sonucu döndürün |
| `"max_tokens"` | Token sınırına ulaşıldı | Yanıt kesilmiştir; sınırı artırmanız gerekebilir |
| `"stop_sequence"` | Bir durdurma dizisiyle karşılaşıldı | Uygulama mantığınıza göre ele alın |
| `"pause_turn"` | Uzun süren bir sunucu aracı turu duraklattı | Claude'un devam etmesi için yanıtı olduğu gibi geri gönderin |
| `"refusal"` | Güvenlik sınıflandırıcıları isteği reddetti | Aynı girdiyi yeniden denemeyin; `stop_details` alanını kontrol edin |
| `"model_context_window_exceeded"` | Bağlam penceresi doldu | Bağlamı kırpın veya özetleyin, ardından devam edin |

Agentic sistemler için `"tool_use"` ve `"end_turn"` en önemli değerlerdir; ajan döngüsünü kontrol ederler.

## 1.4 Sistem Komutu

Sistem komutu, bağlamı ve davranış kurallarını tanımlayan özel bir talimattır. Şunları yapar:
- `messages` dizisinin parçası değildir; `system` alanında ayrı olarak geçirilir
- Kullanıcı mesajlarına göre önceliklidir
- Bir kez yüklenir ve konuşma boyunca uygulanır
- Rolü, kısıtları ve çıktı formatını tanımlamak için kullanılır

**Sınav için önemli:** sistem komutunun ifade edilişi, istenmeyen araç çağrışımları yaratabilir. Örneğin, “müşteriyi her zaman doğrula” gibi bir talimat, gereksiz olduğunda bile modelin `get_customer` aracını aşırı kullanmasına neden olabilir.

## 1.5 Bağlam Penceresi

Bağlam penceresi, modelin tek seferde işleyebileceği toplam metin miktarıdır (token cinsinden). Şunları içerir:
- Sistem komutu
- Tam mesaj geçmişi
- Araç tanımları
- Araç sonuçları

**Başlıca bağlam penceresi sorunları:**

1. **Ortada kaybolma etkisi:** modeller, uzun bir girdinin başındaki ve sonundaki bilgileri güvenilir şekilde işler; ancak ortadaki ayrıntıları kaçırabilir. Önlem: kritik bilgileri başlangıca veya sona yakın yerleştirin.

2. **Araç sonuçlarının birikmesi:** her araç çağrısı bağlama çıktı ekler. Bir araç 40+ alan döndürür, ancak yalnızca 5'i önemliyse bağlamın büyük bölümü boşa harcanır.

3. **Aşamalı özetleme:** geçmiş sıkıştırılırken sayısal değerler, yüzdeler ve tarihler çoğu zaman kaybolur ve muğlaklaşır (“yaklaşık”, “aşağı yukarı”, “birkaç”).

---

# Bölüm 2: Araçlar ve `tool_use`

> Dokümantasyon: [Araç Kullanımı](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 `tool_use` Nedir

`tool_use`, Claude'un harici fonksiyonları çağırmasını sağlayan bir mekanizmadır. Model kodu doğrudan çalıştırmaz; yapılandırılmış bir araç çağrısı isteği üretir, kodunuz bunu yürütür ve sonucu döndürür.

## 2.2 Araç Tanımı

Her araç bir JSON şeması kullanılarak tanımlanır:

```json
{
  "name": "get_customer",
  "description": "Finds a customer by email or ID. Returns the customer profile, including name, email, order history, and account status. Use this tool BEFORE lookup_order to verify the customer's identity. Accepts an email (format: user@domain.com) or a numeric customer_id.",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": {"type": "string", "description": "Customer email"},
      "customer_id": {"type": "integer", "description": "Numeric customer ID"}
    },
    "required": []
  }
}
```

**Bir araç açıklamasının kritik derecede önemli yönleri:**

1. **Açıklama, birincil seçim mekanizmasıdır.** Bir LLM, araçları açıklamalarına göre seçer. Minimal açıklamalar (“Müşteri bilgilerini getirir”), araçlar çakıştığında hatalara yol açar.

2. **Açıklamaya şunları dahil edin:**
   - Aracın ne yaptığı ve ne döndürdüğü
   - Girdi formatları ve örnek değerler
   - Uç durumlar ve kısıtlar
   - Bu aracın benzer alternatiflere kıyasla ne zaman kullanılacağı

3. Araçlar arasında aynı veya çakışan açıklamalardan **kaçının**. `analyze_content` ve `analyze_document` neredeyse aynı açıklamalara sahipse model bunları karıştırır.

4. **Yerleşik araçlar ile MCP araçları:** ajanlar, benzer işlevlere sahip MCP araçları yerine yerleşik araçları (Read, Grep) tercih edebilir. Bunu önlemek için MCP araç açıklamalarını güçlendirin; somut avantajları, benzersiz verileri veya yerleşik araçların sağlayamayacağı bağlamı vurgulayın.

## 2.3 `tool_choice` Parametresi

`tool_choice`, modelin araçları nasıl seçeceğini kontrol eder:

| Değer | Davranış | Ne zaman kullanılır |
|---|---|---|
| `{"type": "auto"}` | Model, araç çağırıp çağırmayacağına veya metinle yanıt verip vermeyeceğine karar verir | Çoğu durum için varsayılan |
| `{"type": "any"}` | Modelin bir araç çağırması **zorunludur** | Garantili yapılandırılmış çıktı gerektiğinde |
| `{"type": "tool", "name": "extract_metadata"}` | Modelin belirli bir aracı çağırması **zorunludur** | Zorunlu ilk adım / yürütme sırası gerektiğinde |

**Önemli senaryolar:**
- `tool_choice: "any"` + birden çok çıkarma aracı → model en uygun olanı seçer, ancak yine de yapılandırılmış çıktı alırsınız
- Zorunlu seçim → belirli bir ilk eylemi garanti etmeniz gerektiğinde (ör. zenginleştirmeden önce `extract_metadata`)
- `{"type": "none"}` → araçlar tanımlı kalır, ancak model metinle yanıt verir

> **Not (güncel dokümantasyon):** sınav, yukarıdaki gibi `auto`, `any` ve zorunlu seçimi ölçer. En yeni modellerde (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1) API, `any` ve zorunlu `tool` seçimini 400 hatasıyla reddeder; bu modellerde garantili yapılandırılmış çıktıyı `strict: true` araçlarından veya `output_config.format` ile alırsınız.

## 2.4 Yapılandırılmış Çıktı İçin JSON Şemaları

JSON şemalarıyla `tool_use` kullanmak, Claude'dan yapılandırılmış çıktı elde etmenin **en güvenilir** yoludur. Araçta `strict: true` ile (veya `output_config.format` üzerinden JSON çıktılarıyla) şunları sağlar:
- Sözdizimsel olarak geçerli JSON'u garanti eder (eksik ayraç yok, sonda fazladan virgül yok)
- Gerekli yapıyı uygular (zorunlu alanlar bulunur)
- Anlamsal doğruluğu garanti **etmez** (değerler yine de yanlış olabilir)

**Şema tasarımı — temel ilkeler:**

```json
{
  "type": "object",
  "properties": {
    "category": {
      "type": "string",
      "enum": ["bug", "feature", "docs", "unclear", "other"]
    },
    "category_detail": {
      "type": ["string", "null"],
      "description": "Details if category = 'other' or 'unclear'"
    },
    "severity": {
      "type": "string",
      "enum": ["critical", "high", "medium", "low"]
    },
    "confidence": {
      "type": "number",
      "description": "0 to 1"
    },
    "optional_field": {
      "type": ["string", "null"],
      "description": "Null if the information was not found in the source"
    }
  },
  "additionalProperties": false,
  "required": ["category", "severity"]
}
```

**Şema tasarımı kuralları:**
1. **Zorunlu ve isteğe bağlı:** alanları yalnızca bilgi her zaman mevcutsa zorunlu olarak işaretleyin. Zorunlu alanlar, veri eksik olduğunda modeli değer uydurmaya iter.
2. **Null atanabilir alanlar:** bulunmayabilecek bilgiler için `"type": ["string", "null"]` kullanın. Model, halüsinasyon üretmek yerine `null` döndürebilir.
3. **`"other"` içeren enum'lar:** önceden tanımladığınız kategorilerin dışındaki verileri kaybetmemek için `"other"` + ayrıntı dizesi ekleyin.
4. **`"unclear"` enum'u:** modelin bir kategoriyi güvenle seçemediği durumlar içindir; dürüst bir `"unclear"`, yanlış bir kategoriden daha iyidir.

## 2.5 Sözdizimsel ve Anlamsal Hatalar

| Hata türü | Örnek | Önlem |
|---|---|---|
| **Sözdizimi** | Geçersiz JSON, yanlış alan türü | JSON şemasıyla `tool_use` (ortadan kaldırır) |
| **Anlamsal** | Toplamlar tutmuyor, değer yanlış alanda, halüsinasyon | Doğrulama kontrolleri, geri bildirimle yeniden deneme (retry with feedback), öz düzeltme (self-correction) |

---

# Bölüm 3: Claude Agent SDK — Agentic Sistemler Kurma

> Dokümantasyon: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hook'lar](https://code.claude.com/docs/en/agent-sdk/hooks) | [Alt-ajanlar](https://code.claude.com/docs/en/agent-sdk/subagents) | [Oturumlar](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Ajan Döngüsü (agentic loop) Nedir

Ajan döngüsü, otonom görev yürütme için temel kalıptır. Model yalnızca yanıt vermez; bir eylemler dizisi gerçekleştirir:

```
1. Send a request to Claude with tools
2. Receive a response
3. Check stop_reason:
   - "tool_use" -> execute the tool, append the result to history, go back to step 1
   - "end_turn" -> the task is complete, show the result to the user
4. Repeat until completion
```

**Bu, model güdümlü bir yaklaşımdır:** Bir sonraki hangi aracın çağrılacağına, bağlama ve önceki araç sonuçlarına göre Claude karar verir. Bu, eylem sırasının sabit olduğu sabit kodlanmış karar ağaçlarından farklıdır.

**Anti-pattern'ler (kötü kalıplar) (kaçının):**
- Tamamlanmayı saptamak için asistan metnini ayrıştırmak (“Görev tamamlandı”)
- Birincil durma koşulu olarak keyfi bir yineleme sınırı (ör. `max_iterations=5`) kullanmak
- Tamamlanma sinyali olarak asistanın metinsel içerik üretip üretmediğini kontrol etmek

**Doğru yaklaşım:** tek güvenilir tamamlanma sinyali `stop_reason == "end_turn"` değeridir.
## 3.2 `AgentDefinition` Yapılandırması

`AgentDefinition`, Claude Agent SDK'da ajan yapılandırma nesnesidir:

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Temel parametreler:**
- `description` — ajanın kimliği ve açıklaması
- `prompt` — yönergeleri içeren sistem komutu
- `tools` — izin verilen araçların listesi (en az ayrıcalık ilkesi)

## 3.3 Merkez-Uç (Hub-and-Spoke): Koordinatör (Coordinator) ve Alt-Ajanlar (Subagents)

Çoklu-ajan mimari genellikle merkez-uç topolojisi olarak kurulur:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Koordinatör şunlardan sorumludur:**
- Görevi alt görevlere ayrıştırmak
- Hangi alt-ajanların gerektiğine karar vermek (dinamik seçim)
- Çalışmayı alt-ajanlara devretmek
- Sonuçları toplamak ve doğrulamak
- Hataları ve yeniden denemeleri (retry) yönetmek
- Sonuçları kullanıcıya iletmek

**Kritik ilke: alt-ajanların bağlamı yalıtılmıştır.**
- Alt-ajanlar koordinatörün konuşma geçmişini otomatik olarak **devralmaz**
- Gerekli tüm bağlam, alt-ajan prompt'una **açıkça aktarılmalıdır**
- Alt-ajanlar çağrılar arasında bellek paylaşmaz
- Tüm iletişim koordinatör üzerinden akar (gözlemlenebilirlik ve hata denetimi için)

## 3.4 Alt-Ajanları Başlatmak İçin `Task` Aracı

Alt-ajanlar `Task` aracı üzerinden başlatılır:

> **Not (güncel dokümantasyon):** Claude Code v2.1.63 aracın adını `Agent` olarak değiştirdi ve Agent SDK de `Agent` kullanıyor. Sınav kılavuzu hâlâ `Task` adını kullanıyor, bu yüzden sınavda bu adı bekleyin.

```python
# The coordinator's allowedTools must include "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**Bağlamın açıkça aktarılması zorunludur:**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**Paralel başlatma:** bir koordinatör tek bir yanıtta birden fazla `Task` çağırabilir; alt-ajanlar paralel çalışır:

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 Agent SDK'da hook'lar

Hook'lar, ajan yaşam döngüsünün belirli noktalarında araya girmeyi ve dönüştürmeyi sağlar.

**PostToolUse**, bir araç sonucunu modele verilmeden önce yakalar:

```python
# Example: normalize date formats from different MCP tools
async def normalize_dates(input_data, tool_use_id, context):
    # Convert Unix timestamp -> ISO 8601
    # Convert "Mar 5, 2025" -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**Giden çağrıyı yakalayan hook**, politikayı ihlal eden eylemleri engeller:

```python
# Example: block refunds above $500
async def enforce_refund_limit(input_data, tool_use_id, context):
    if input_data["tool_input"].get("amount", 0) > 500:
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Refunds above $500 go to escalate_to_human",
        }}
    return {}

options = ClaudeAgentOptions(hooks={"PreToolUse": [
    HookMatcher(matcher="mcp__support__process_refund", hooks=[enforce_refund_limit])]})
```

**Temel fark: hook'lar ve prompt yönergeleri**

| Nitelik | Hook'lar | Prompt yönergeleri |
|---|---|---|
| Güvence | **Deterministik** (100%) | **Olasılıksal** (>90%, 100% değil) |
| Ne zaman kullanılır | Kritik iş kuralları, finansal işlemler, uyumluluk | Genel tercihler, öneriler, biçimlendirme |
| Örnek | $500 üzerindeki iadeleri engelle | “İnsana yönlendirmeden önce çözmeye çalış” |

**Kural:** başarısızlığın finansal, hukuki veya güvenlik sonuçları varsa prompt'ları değil, hook'ları kullanın.

# Bölüm 4: Model Context Protocol (MCP)

> Dokümantasyon: [MCP](https://modelcontextprotocol.io/) | [Araçlar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Kaynaklar](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Sunucular](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 MCP Nedir

Model Context Protocol (MCP), harici sistemleri Claude'a bağlamak için kullanılan açık bir protokoldür. MCP üç temel kaynak türü tanımlar:

1. **Araçlar** — ajanın eylem gerçekleştirmek için çağırabileceği fonksiyonlar (CRUD işlemleri, API çağrıları, komut yürütme)
2. **Kaynaklar** — ajanın bağlam edinmek için okuyabileceği veriler (dokümantasyon, veritabanı şemaları, içerik katalogları)
3. **Prompt'lar** — yaygın görevler için önceden tanımlanmış prompt şablonları

## 4.2 MCP Sunucuları

MCP sunucusu, MCP protokolünü uygulayan ve araçlar/kaynaklar sağlayan bir süreçtir. Bir MCP sunucusuna bağlandığınızda:
- Tüm araçlar otomatik olarak keşfedilir
- Bağlı tüm sunuculardaki araçlar aynı anda kullanılabilir olur
- Araç açıklamaları, modelin bunları nasıl kullanacağını belirler

## 4.3 MCP Sunucularını Yapılandırma

**Proje yapılandırması (`.mcp.json`)** — ekip kullanımı için:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_TOKEN}"
      }
    },
    "atlassian": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v2/mcp"
    }
  }
}
```

**Temel noktalar:**
- `.mcp.json` proje kökünde tutulur ve sürüm kontrolünde yönetilir
- Ortam değişkenleri (`${GITHUB_TOKEN}`) gizli bilgiler için kullanılır; token'ların kendisi commit'lenmez
- Atlassian sunucusu (Jira, Confluence) dosyada token gerektirmez: herkes `/mcp` ile OAuth üzerinden oturum açar
- Tüm proje katılımcıları tarafından kullanılabilir

**Kullanıcı yapılandırması (`~/.claude.json`)** — kişisel/deneysel sunucular için:
- Kullanıcının ev dizininde tutulur
- Sürüm kontrolü üzerinden paylaşılmaz
- Kişisel deneyler ve testler için uygundur

**Sunucu seçimi:**
- Standart entegrasyonlar (Jira, GitHub, Slack) için mevcut topluluk MCP sunucularını tercih edin
- Yalnızca benzersiz, ekibe özgü iş akışları (workflow) için kendi sunucularınızı oluşturun

## 4.4 MCP'de `isError` Bayrağı

Bir MCP aracı bir hatayla karşılaştığında, yanıtta `isError: true` kullanır. Bu, ajana çağrının başarısız olduğunu bildirir.

**Yapılandırılmış hata (iyi):**

```json
{
  "isError": true,
  "content": [
    {"type": "text", "text": "The service is temporarily unavailable. Timeout while calling the orders API. order_id=12345"}
  ],
  "structuredContent": {
    "errorCategory": "transient",
    "isRetryable": true,
    "message": "The service is temporarily unavailable. Timeout while calling the orders API.",
    "attempted_query": "order_id=12345",
    "partial_results": null
  }
}
```

**Genel hata (anti-pattern (kötü kalıp)):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

Genel bir hata, ajana karar vermek için hiçbir bilgi sağlamaz: yeniden denemeli mi, sorguyu değiştirmeli mi, yoksa insana mı yönlendirmeli?

## 4.5 MCP Kaynakları

Kaynaklar, bir ajanın eylem gerçekleştirmeden bağlam elde etmek için isteyebileceği verilerdir:

- İçerik katalogları (ör. tüm proje görevlerinin listesi, hiyerarşik gezinme)
- Veritabanı şemaları (veri yapısını anlama)
- Dokümantasyon (API referansları, kurum içi kılavuzlar)
- Sorun/görev özetleri

**Kaynağın avantajı:** ajanın hangi verilerin mevcut olduğunu anlamak için keşif amaçlı araç çağrıları yapması gerekmez. Bir kaynak, anında bir “harita” sağlar.

---

# Bölüm 5: Claude Code — Yapılandırma ve İş Akışları

> Dokümantasyon: [Claude Code](https://code.claude.com/docs/en/overview) | [Bellek / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hook'lar](https://code.claude.com/docs/en/hooks) | [Alt-ajanlar](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 CLAUDE.md Hiyerarşisi

CLAUDE.md, Claude Code için yönerge dosyası/dosyalarıdır. Üç düzeyli bir hiyerarşi vardır:

```
1. User-level: ~/.claude/CLAUDE.md
   - Applies only to that user
   - NOT shared via VCS
   - Personal preferences and working style

2. Project-level: .claude/CLAUDE.md or a root CLAUDE.md
   - Applies to all project contributors
   - Managed via VCS
   - Coding standards, testing standards, architectural decisions

3. Directory-level: CLAUDE.md in subdirectories
   - Applies when working with files in that directory
   - Conventions specific to that part of the codebase
```

**Yaygın hata:** yeni bir ekip üyesi proje yönergelerini alamaz; çünkü bunlar `.claude/CLAUDE.md` (proje düzeyi) yerine `~/.claude/CLAUDE.md` (kullanıcı düzeyi) içine yerleştirilmiştir.

## 5.2 `@path` Söz Dizimi (Dosya İçe Aktarımları)

CLAUDE.md, `@path` kullanarak harici dosyalara başvurabilir; bu da yapılandırmayı modüler hale getirir:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**`@path` kuralları:**
- Dosya yolunun hemen önünde `@` kullanın (boşluk olmadan)
- Göreli ve mutlak yollar desteklenir
- Göreli yollar, içe aktarımı içeren dosyaya göre çözümlenir
- İçe aktarılan dosyalar da başka dosyaları içe aktarabilir, en fazla dört seviye derinliğe kadar

Bu, yinelemeyi önler ve her paketin yalnızca ilgili standartları içermesine olanak tanır.

## 5.3 `.claude/rules/` Dizini

`.claude/rules/`, kuralları konuya göre düzenlemek için kullanılan, monolitik CLAUDE.md'ye bir alternatiftir:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**Temel özellik: koşullu yükleme için `paths` içeren YAML frontmatter:**

```yaml
---
paths: ["src/api/**/*"]
---

For API files, use async/await with explicit error handling.
Each endpoint must return a standard response wrapper.
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

Tests must use describe/it blocks.
Use data factories instead of hardcoding.
Do not mock the database—use a test database.
```

**Nasıl çalışır:**
- Bir kural, **yalnızca** Claude, `paths` desenine uyan bir dosyayı okuduğunda, yazdığında veya düzenlediğinde yüklenir
- Bu, bağlamdan ve token'lardan tasarruf sağlar; ilgisiz kurallar yüklenmez
- Glob desenleri, konumdan bağımsız olarak dosya türüne göre kurallar uygulamanızı sağlar (kod tabanının geneline dağılmış testler için idealdir)

**`paths` ile `.claude/rules/` ne zaman, dizin düzeyi CLAUDE.md ne zaman kullanılmalı:**
- `.claude/rules/` + `paths` — kurallar birçok dizine yayılmış dosyalara uygulanıyorsa (testler, migrasyonlar)
- Dizin düzeyi CLAUDE.md — kurallar belirli bir dizine bağlıysa ve başka yerde gerekli değilse

## 5.4 Özel Slash Komutları ve Skills

> **Not:** mevcut Claude Code sürümünde, özel komutlar (`.claude/commands/`) Skills (`.claude/skills/`) ile birleştirilmiştir. Her iki format da `/name` komutları oluşturur. Sınav kılavuzu `.claude/commands/`'a atıfta bulunur; bu format hâlâ desteklenmektedir.

Eğik çizgi komutları (slash command), `/name` üzerinden çağrılan yeniden kullanılabilir prompt şablonlarıdır:

**`.claude/commands/` formatı (eski, destekleniyor):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**`.claude/skills/` formatı (güncel):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**Proje komutları** (`.claude/commands/` veya `.claude/skills/`):
- Sürüm kontrolünde saklanır ve repo klonlandığında herkes tarafından kullanılabilir
- Ekip genelinde tutarlı iş akışları sağlar

**Kullanıcı komutları** (`~/.claude/commands/` veya `~/.claude/skills/`):
- VCS üzerinden paylaşılmayan kişisel komutlar
- Bireysel iş akışları için
## 5.5 Skills — `.claude/skills/`

Skills, SKILL.md frontmatter'ı aracılığıyla yapılandırılan gelişmiş komutlardır:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**Frontmatter parametreleri:**

| Parametre | Açıklama |
|---|---|
| `context: fork` | Skill'i yalıtılmış bir alt-ajan içinde çalıştırır. Ayrıntılı çıktı ana oturumu kirletmez |
| `allowed-tools` | Hangi araçların kullanılabileceğini sınırlar (güvenlik; örneğin izin verilmemişse skill dosyaları silemez) |
| `argument-hint` | Parametresiz çağrıldığında argüman isteyen ipucu |

> **Not (güncel dokümantasyon):** bugünkü Claude Code'da `allowed-tools` listelenen araçları önceden onaylar (skill çalışırken izin istemi çıkmaz) ve diğer araçları kaldırmaz; araçları engellemek için `disallowed-tools` veya ayarlarda bir deny kuralı kullanın (5.11). `argument-hint`, otomatik tamamlamada gösterilen ipucudur, ör. `[directory]`.

**Skill ile CLAUDE.md ne zaman kullanılmalı:**
- **Skill** — belirli bir görev için isteğe bağlı çağrı (inceleme, analiz, üretim)
- **CLAUDE.md** — her zaman yüklenen genel standartlar ve konvansiyonlar

**Kişisel skill'ler (`~/.claude/skills/`):**
- Takım arkadaşlarınızı etkilememek için farklı adlar altında kişisel varyantlar oluşturun

## 5.6 Planlama Modu ve Doğrudan Yürütme

**Planlama modu:**
- Model yalnızca araştırır ve planlar; değişiklik yapmaz
- Kod tabanını keşfetmek için Read, Grep, Glob kullanır
- Kullanıcının onaylayacağı bir uygulama planı üretir
- Yan etkisiz, güvenli keşif sağlar

**Planlama modu ne zaman kullanılmalı:**
- Büyük değişiklikler (onlarca dosya)
- Birden fazla makul yaklaşım (mikroservisler: sınırlar nasıl tanımlanmalı?)
- Mimari kararlar (hangi framework? hangi yapı?)
- Aşina olunmayan kod tabanı (değiştirmeden önce anlamanız gerekir)
- 45+ dosyayı etkileyen kütüphane geçişleri

**Doğrudan yürütme ne zaman kullanılmalı:**
- Net bir stack trace'i olan tek dosyalık düzeltmeler
- Tek bir doğrulama kontrolü ekleme
- İyi anlaşılmış, belirsizlik taşımayan değişiklikler

**Birleşik yaklaşım:**
1. İnceleme ve tasarım için planlama modu
2. Kullanıcı planı onaylar
3. Onaylanan planı uygulamak için doğrudan yürütme

**Keşif alt-ajanı** — kod tabanını keşfetmeye yönelik uzmanlaşmış bir alt-ajan:
- Ayrıntılı çıktıyı ana bağlamdan yalıtır
- Yalnızca özet döndürür
- Çok aşamalı görevlerde bağlam penceresinin (context window) tükenmesini önler

## 5.7 `/compact` Komutu

`/compact`, bağlamı sıkıştırmaya yarayan yerleşik bir komuttur:
- Bağlam penceresinde yer açmak için önceki geçmişi özetler
- Bağlamın ayrıntılı araç çıktısıyla dolduğu uzun inceleme oturumlarında kullanılır
- Risk: kesin sayısal değerler, tarihler ve belirli ayrıntılar özetleme sırasında kaybolabilir

## 5.8 `/memory` Komutu

`/memory`, oturumlar arasında belleği yönetmeye yarayan yerleşik bir komuttur:
- Kullanıcı ve proje kapsamlarındaki `CLAUDE.md`, `CLAUDE.local.md` ve diğer bellek dosyalarınızı listeler; birini seçtiğinizde düzenleyicinizde açılır (henüz var olmayan bir dosya oluşturulur)
- Ayrıca otomatik belleği (auto memory) açıp kapatır ve Claude'un orada kaydettiği notları açar
- Bu dosyalara kaydettikleriniz her oturumun başında otomatik olarak yüklenir
- Proje konvansiyonlarını, kullanıcı tercihlerini, sık kullanılan komutları ve mevcut çalışma bağlamını saklamak için kullanışlıdır
- Aynı talimatları her oturumda yeniden açıklamaya alternatiftir

## 5.9 CI/CD için Claude Code CLI

**`-p` (veya `--print`) bayrağı:**

```bash
claude -p "Analyze this pull request for security issues"
```

- Etkileşimsiz mod: prompt'u işler, stdout'a yazdırır ve çıkar
- Kullanıcı girdisi beklemez
- Claude'u CI/CD işlem hatlarında (pipeline) çalıştırmanın tek doğru yolu

**CI için yapılandırılmış çıktı:**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — JSON biçiminde çıktı
- `--json-schema` — çıktıyı bir şemaya göre doğrular
- Sonuç ayrıştırılarak satır içi PR yorumları otomatik olarak gönderilebilir
- Doğrulanmış JSON, sonucun `structured_output` alanında bulunur

**Gözetimsiz çalıştırmalar için sınırlar ve prompt'lar:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — agentic tur sayısını sınırlar (yalnızca print modunda)
- `--max-budget-usd` — tahmini harcama bu tutara ulaştığında çalıştırmayı durdurur (yalnızca print modunda)
- `--system-prompt` varsayılan sistem prompt'unun tamamını değiştirir; `--append-system-prompt` ona ekleme yapar ve Claude Code'un yerleşik talimatlarını korur, CI'da genellikle daha güvenli seçimdir

**`REVIEW.md`** yalnızca kod incelemesine yönelik depo talimatlarını içerir: neyin işaretleneceği ve neyin atlanacağı. Code Review bu dosyayı pull request'in kendi değişikliklerinden değil, her zaman temel daldan okur; böylece bir pull request kendi inceleme kurallarını yeniden yazamaz. Genel konvansiyonlar CLAUDE.md'de kalır.

**Oturum bağlamı izolasyonu:**
Kod üreten Claude oturumu, çoğu zaman aynı kodu incelemede daha az etkilidir (model akıl yürütme bağlamını korur ve kendi kararlarını sorgulama olasılığı azalır). İnceleme için bağımsız bir örnek kullanın.

**Yinelenen yorumları önleme:**
Yeni commit'lerden sonra yeniden inceleme yaparken, önceki inceleme sonuçlarını bağlama dahil edin ve Claude'a yalnızca yeni veya çözülmemiş sorunları raporlamasını söyleyin.

## 5.10 `fork_session` ve Oturum Yönetimi

**`--resume <session-name>`** adlandırılmış bir oturumu sürdürür:

```bash
claude --resume investigation-auth-bug
```

- Kaydedilmiş bağlamla önceki bir konuşmayı sürdürür
- Birden fazla oturuma yayılan uzun incelemeler için kullanışlıdır
- Risk: önceki oturumdan sonra dosyalar değiştiyse araç sonuçları güncelliğini yitirmiş olabilir

**`fork_session`**, paylaşılan bağlamdan bağımsız bir dal oluşturur:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- İki fork da dal noktasına kadarki bağlamı devralır
- Sonrasında bağımsız biçimde ayrışırlar
- Yaklaşımları veya test stratejilerini karşılaştırmak için kullanışlıdır
- `fork_session=True` Agent SDK seçeneğidir; CLI'da aynı şey `claude --resume investigation-auth-bug --fork-session` ile yapılır

**Sürdürmek yerine ne zaman yeni oturum başlatılmalı:**
- Araç sonuçları güncelliğini yitirmiştir (dosyalar değişmiştir)
- Aradan çok zaman geçmiştir ve bağlam zayıflamıştır
- Eski araç verileriyle sürdürmek yerine "Bulduklarımızın kısa bir özeti: ..." ile yeniden başlamak daha iyidir

## 5.11 İzin Kuralları ve Hook'lar

Bir kuralın nereye konacağı, ne kadar katı uygulanması gerektiğine bağlıdır:

| Neye ihtiyacınız var | Nereye konur | Neden |
|---|---|---|
| Bir tercih ("pnpm tercih et", "fonksiyonları küçük tut") | CLAUDE.md | Modelin izlediği bir yönlendirmedir; hiçbir şey bunu zorunlu kılmaz |
| Bir yasak ("`.env` dosyasını asla okuma", "`git push` yok") | Ayarlarda bir izin kuralı | Claude Code bunu araç çalışmadan önce kontrol eder |
| Her seferinde çalışması gereken bir eylem (her düzenlemeden sonra biçimlendirme) | Bir hook | Model ne karar verirse versin, eşleşen her olayda çalışır |

**İzin kuralları** `.claude/settings.json` (ekiple paylaşılır), `.claude/settings.local.json` (kişisel, commit edilmez) veya `~/.claude/settings.json` (tüm projeleriniz) dosyalarında bulunur:

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- Kurallar önce deny, sonra ask, sonra allow sırasıyla değerlendirilir; ilk eşleşme kazanır
- Daha dar bir allow kuralı, geniş bir deny kuralından istisna açamaz
- "allow" yanıtı veren bir PreToolUse hook'u, eşleşen bir deny kuralını aşamaz

Aynı ayar dosyalarındaki **hook'lar**, bir yaşam döngüsü olayında bir komut çalıştırır:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "./scripts/format-changed.sh" }]
      }
    ]
  }
}
```

- Olaylar Agent SDK hook'larıyla aynıdır (3.5): `PreToolUse`, `PostToolUse` ve diğerleri; kod yerine ayarlarda yapılandırılır
- Bir `PreToolUse` komut hook'u, bir çağrıyı 2 koduyla çıkarak (stderr çıktısı Claude'a gider) veya `"permissionDecision": "deny"` içeren JSON yazdırarak engeller

---

# Bölüm 6: Prompt Mühendisliği — İleri Teknikler

> Dokümantasyon: [Prompt Mühendisliği](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot Prompt Kullanımı

Few-shot prompt kullanımı, beklenen davranışı göstermek için prompt'a 2–4 girdi/çıktı örneği eklemektir.

**Few-shot neden metinsel açıklamalardan daha etkilidir:**
- “Daha kesin ol” gibi belirsiz bir talimat birçok farklı şekilde yorumlanabilir
- Bir örnek, beklenen formatı ve karar mantığını açıkça gösterir
- Model kalıbı yeni vakalara geneller (yalnızca örnekleri tekrar etmez)

**Few-shot örnek türleri ve ne zaman kullanılacakları:**

1. **Belirsiz senaryolar için örnekler:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **Çıktı biçimlendirme için örnekler:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **Kabul edilebilir kodu sorunlu koddan ayırmak için örnekler:**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **Farklı belge formatlarından çıkarım için örnekler:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Gayriresmî ölçümler için örnekler:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Few-shot, tamamen kural tabanlı talimatlar için fazla çeşitli olan gayriresmî ve standart dışı ölçü birimlerini çıkarmada özellikle etkilidir.

**Prompt'larda format normalleştirme kuralları:**
Yapılandırılmış çıktı için katı JSON şemaları kullanırken prompt'a normalleştirme kuralları ekleyin:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

Bu, JSON sözdizimsel olarak geçerli olsa bile değerlerin tutarsız olduğu semantik hataları önler.

## 6.2 Açık Kriterler ile Belirsiz Talimatlar

**Kötü (belirsiz):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**İyi (açık kriterler):**

```
Flag a comment as problematic ONLY if:
1. The comment describes behavior that CONTRADICTS the actual code behavior
2. The comment references a non-existent function or variable
3. A TODO/FIXME comment refers to a bug that has already been fixed in code

Do NOT flag:
- Comments that are merely stylistically outdated
- Comments with minor wording inaccuracies
- Missing comments (that is a separate category)
```

**Önem derecesi kriterlerini örneklerle tanımlayın:**

```
CRITICAL: Runtime failure for users
  Example: NullPointerException while processing a payment

HIGH: Security vulnerability
  Example: SQL injection, XSS, missing authorization checks

MEDIUM: Logic bug without immediate impact
  Example: Wrong sorting, off-by-one error

LOW: Code quality
  Example: Duplication, suboptimal algorithm for small data
```

## 6.3 Prompt Zincirleme (Prompt Chaining)

Prompt zincirleme, karmaşık bir görevi odaklı adımlar dizisine böler:

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**Bu neden önemlidir:**
- Model aynı anda çok fazla dosya aldığında, bazı dosyalardaki bug'ları kaçırıp diğerleri hakkında yüzeysel yorumlar yapabileceği için **dikkat seyrelmesini** önler
- Dosya başına tutarlı analiz kalitesi sağlar
- Dosyalar arası etkileşimlerin ayrı analiz edilmesine olanak tanır

**Prompt zincirleme ile dinamik ayrıştırma ne zaman kullanılmalı:**
- **Prompt zincirleme** — öngörülebilir, tekrarlanabilir görevler (kod incelemesi, dosya geçişleri)
- **Dinamik ayrıştırma** — alt görevlerin ancak yürütme sırasında netleştiği açık uçlu incelemeler

## 6.4 “Görüşme” Kalıbı

Bir çözümü uygulamadan önce Claude netleştirici sorular sorar:

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**Bunun yararlı olduğu durumlar:**
- Aşina olunmayan alanlar (fintech, sağlık, hukuk sistemleri)
- Dolaylı etkileri açık olmayan görevler (önbellek stratejileri, hata modları)
- En iyi seçimin bağlama bağlı olduğu birden fazla uygulanabilir yaklaşım

## 6.5 Doğrulama ve Geri Bildirimle Yeniden Deneme

Çıkarılan veri doğrulamadan geçemediğinde:

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**Yeniden denemenin etkili olacağı durumlar:**
- Format hataları (tarih yanlış formatta)
- Yapısal hatalar (bir alan yanlış konuma yerleştirilmiş)
- Aritmetik tutarsızlıklar (model yeniden kontrol edebilir)

**Yeniden denemenin yardımcı OLMAYACAĞI durumlar:**
- Bilgi kaynak belgede yoktur
- Gerekli bağlam dışsaldır (veri, sağlanmamış başka bir belgededir)

**Bir doğrulama aracı olarak Pydantic:**
Pydantic, şema tabanlı veri doğrulama için kullanılan bir Python kütüphanesidir. Sınav açısından temel noktalar şunlardır:
- **Yapısal doğrulama:** Claude'dan JSON aldıktan sonra kodda kontrol edilen tipler, zorunluluk ve enum kısıtları
- **Anlamsal doğrulama:** özel doğrulayıcılar iş mantığını zorunlu kılar (kalemlerin toplamı toplam tutara eşittir; start_date < end_date)
- **Doğrula-yeniden dene döngüleri:** Pydantic doğrulaması başarısız olduğunda bir hata mesajı oluşturun ve hata bağlamıyla Claude'a yeniden prompt verin
- **JSON Schema üretimi:** Pydantic modelleri `tool_use` için JSON Schema üretebilir ve tek doğruluk kaynağı sağlar
## 6.6 Öz düzeltme

İç çelişkileri saptamak için bir kalıp:

```json
{
  "stated_total": "$150.00",
  "calculated_total": "$145.00",
  "conflict_detected": true,
  "line_items": [
    {"name": "Widget A", "price": 75.00},
    {"name": "Widget B", "price": 70.00}
  ]
}
```

Model hem belirtilen değeri hem de hesaplanan değeri çıkarır; bu ikisi farklıysa `conflict_detected`, tutarsızlığı ele almanızı sağlar.

---

# Bölüm 7: Message Batches API

> Dokümantasyon: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Genel bakış

Message Batches API, istek gruplarını asenkron olarak işlenmek üzere göndermenizi sağlar:

| Öznitelik | Değer |
|---|---|
| Tasarruf | Eşzamanlı çağrılara kıyasla **50%** |
| İşleme penceresi | En fazla **24 saat** (gecikme için SLA garantisi yoktur) |
| Batch boyut sınırı | Batch başına **100.000** istek veya **256 MB**, hangisine önce ulaşılırsa |
| Çok turlu araç çağırma | **Desteklenmez** (bir istek = bir yanıt) |
| Korelasyon | İsteği ve yanıtı ilişkilendirmek için `custom_id` alanı |

Batch boyut sınırını aşan işler birden fazla batch'e bölünmelidir.

## 7.2 Batch API ile eşzamanlı API ne zaman kullanılmalı?

| Görev | API | Neden |
|---|---|---|
| Birleştirme öncesi PR kontrolü | **Eşzamanlı** | Geliştirici bekliyordur; 24 saat kabul edilemez |
| Gece çalışacak teknik borç raporu | **Batch** | Sonuç sabaha gereklidir; 50% tasarruf sağlar |
| Haftalık güvenlik denetimi | **Batch** | Acil değildir; 50% tasarruf sağlar |
| Etkileşimli kod incelemesi | **Eşzamanlı** | Anında yanıt gerekir |
| 10.000 belge işleme | **Batch** | Toplu işleme yapılır; tasarruf belirgindir |

## 7.3 `custom_id` kullanımı

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Extract data from: ..."}]
  }
}
```

`custom_id` şunları yapmanızı sağlar:
- Sonucu özgün belgeyle ilişkilendirme
- Hata durumunda yalnızca başarısız belgeleri yeniden gönderme
- Başarılı belgeleri yeniden işlemekten kaçınma

## 7.4 Toplu işlerde hataları yönetme

1. 100 belgelik bir toplu iş gönderin
2. 95'i başarılı olur; 5'i başarısız olur (bağlam sınırı aşılmıştır)
3. Hataları `custom_id` ile belirleyin
4. Stratejiyi değiştirin (ör. uzun belgeleri parçalara bölün)
5. Yalnızca başarısız olan 5 belgeyi yeniden gönderin

## 7.5 SLA planlaması

Bir sonuca 30 saat içinde ihtiyacınız varsa ve Batch API'nin tamamlanması 24 saate kadar sürebiliyorsa:
- Gönderim penceresi: 30 - 24 = **6 saat**
- Toplu işler, son teslim tarihinden en geç 24 saat önce gönderilmelidir
- Sık gönderimler için 4 saatlik pencerelere bölün

---

# Bölüm 8: Görev ayrıştırma (task decomposition) stratejileri

## 8.1 Sabit işlem hatları (prompt zincirleme)

Her adım önceden tanımlanır:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**Ne zaman kullanılır:**
- Görev yapısı öngörülebilirdir (incelemeler her zaman aynı şablonu izler)
- Tüm adımlar baştan bellidir
- Kararlılık ve tekrarlanabilirlik gerekir

## 8.2 Dinamik uyarlamalı ayrıştırma

Alt görevler, ara sonuçlara göre oluşturulur:

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**Ne zaman kullanılır:**
- Ucu açık araştırma görevleri
- Kapsamın tamamı baştan bilinmediğinde
- Her adım önceki adımın sonuçlarına bağlı olduğunda

## 8.3 Çok geçişli kod incelemesi

10+ dosyalı pull request'ler için:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**14 dosya üzerinden tek geçiş neden kötüdür:**
- Dikkat seyrelmesi: bazı dosyalar derinlemesine, bazıları yüzeysel analiz edilir
- Tutarsız yorumlar: bir kalıp bir dosyada işaretlenirken başka bir dosyada onaylanır
- Kaçırılan hatalar: bilişsel yük fazlalığı nedeniyle bariz hatalar atlanır

---

# Bölüm 9: Eskalasyon ve human-in-the-loop

## 9.1 Ne zaman insana yönlendirmek gerekir

**Eskalasyon tetikleyicileri (net kurallar):**

| Durum | Eylem |
|---|---|
| Müşteri açıkça “bana bir yönetici bağlayın” der | Hemen insana yönlendirin; çözmeye çalışmayın |
| Politika isteği kapsamıyordur | İnsana yönlendirin (ör. politika bu konuda sessizken rakip fiyat eşleştirme talebi) |
| Ajan ilerleme kaydedemiyordur | Makul sayıda denemeden sonra insana yönlendirin |
| Bir eşiğin üzerindeki finansal işlem | İnsana yönlendirin (tercihen prompt ile değil, hook ile zorunlu kılınarak) |
| Müşteri ararken birden fazla eşleşme bulunur | Ek tanımlayıcılar isteyin; tahmin yürütmeyin |

**Güvenilir bir tetikleyici OLMAYANLAR:**

| Güvenilmez yöntem | Neden başarısız olur |
|---|---|
| Duygu analizi | Müşterinin ruh hâli, vakanın karmaşıklığıyla korelasyon göstermez |
| Modelin kendi verdiği güven puanı (1–10) | Model kendinden emin biçimde yanılıyor olabilir; kalibrasyonu zayıftır |
| Otomatik bir sınıflandırıcı | Aşırı mühendisliktir; elinizde olmayan eğitim verisi gerektirebilir |

## 9.2 Eskalasyon kalıpları

**Anında eskalasyon:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**Çözüm denemesinden sonra eskalasyon:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**Nüanslı eskalasyon (kabul et → çöz → tekrarda insana yönlendir):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

Temel ilke: önce duyguyu kabul edin, ardından somut bir çözüm önerin ve yalnızca müşteri bir insanla görüşme isteğini tekrarlarsa insana yönlendirin. İlk memnuniyetsizlik ifadesinde insana yönlendirmeyin (bu, yönetici istemekle aynı şey değildir).

**Politika boşluğu için eskalasyon:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 Yapılandırılmış devir (handoff) protokolleri

Eskalasyonda ajan, insana yapılandırılmış bir özet aktarmalıdır:

```json
{
  "customer_id": "CUST-12345",
  "customer_name": "Ivan Petrov",
  "issue_summary": "Refund request for a damaged item",
  "order_id": "ORD-67890",
  "root_cause": "Item arrived damaged; photos attached",
  "actions_taken": [
    "Verified customer via get_customer",
    "Confirmed order via lookup_order",
    "Offered a standard replacement — customer insists on a refund"
  ],
  "refund_amount": "$89.99",
  "recommended_action": "Approve a full refund",
  "escalation_reason": "Customer requested to speak with a manager"
}
```

İnsan operatör tam konuşma dökümüne erişemez; yalnızca bu özeti görür. Bu nedenle özet eksiksiz ve kendi başına anlaşılır olmalıdır.

## 9.4 Güven kalibrasyonu ve insan gözetimi

Veri çıkarma sistemleri için:

1. **Alan düzeyinde güven puanları:** model, çıkarılan her alan için bir güven puanı üretir
2. **Kalibrasyon:** eşikleri ayarlamak için etiketli doğrulama kümeleri kullanın
3. **Yönlendirme:**
   - Yüksek güven + kararlı doğruluk -> otomatik işleme
   - Düşük güven veya belirsiz kaynaklar -> insan incelemesi

**Katmanlı rastgele örnekleme:**
- Yüksek güven düzeyli çıkarımlarda bile düzenli olarak bir örneği denetleyin
- Genel 97% doğruluk, belirli bir belge türünde 40% hatayı gizleyebilir
- Doğruluğu yalnızca genel toplamda değil, belge türüne ve alana göre analiz edin

---

# Bölüm 10: Çoklu-ajan sistemlerde hata yönetimi

## 10.1 Hata kategorileri

| Kategori | Örnekler | Yeniden denenebilir | Ajan eylemi |
|---|---|---|---|
| **Geçici** | Zaman aşımı, 503, ağ hatası | Evet | Üstel backoff ile yeniden deneyin |
| **Doğrulama** | Geçersiz girdi formatı, eksik zorunlu alan | Hayır (girdiyi düzeltin) | İsteği değiştirin ve yeniden deneyin |
| **İş kuralı** | Politika ihlali, eşik aşımı | Hayır | Kullanıcıya açıklayın; bir alternatif önerin |
| **İzin** | Erişim reddedildi | Hayır | İnsana yönlendirin |

## 10.2 Hata yönetimi anti-pattern'leri (kötü kalıpları)

| Anti-pattern | Sorun | Doğru yaklaşım |
|---|---|---|
| Genel “arama kullanılamıyor” durumu | Koordinatör nasıl toparlanacağına karar veremez | Hata türünü, sorguyu, kısmi sonuçları ve alternatifleri döndürün |
| Sessizce bastırma (boş sonuç = başarı) | Koordinatör eşleşme olmadığını düşünür, oysa bu bir hatadır | “Sonuç yok” ile “arama hatası”nı ayırın |
| Tek bir hatada tüm iş akışını durdurma | Tüm kısmi sonuçları kaybedersiniz | Kısmi sonuçlarla devam edin; boşlukları not edin |
| Alt-ajan içinde sonsuz yeniden denemeler | Gecikme ve boşa harcanan kaynaklar | Yerel toparlanma (1–2 yeniden deneme), ardından koordinatöre iletme |

## 10.3 Yapılandırılmış bir alt-ajan hatası

```json
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted_query": "AI impact on music industry 2024",
  "partial_results": [
    {"title": "AI Music Generation Report", "url": "...", "relevance": 0.8}
  ],
  "alternative_approaches": [
    "Try a narrower query: 'AI music composition tools'",
    "Use an alternative data source"
  ],
  "coverage_impact": "Not covered: AI impact on music production"
}
```

Bu, koordinatöre karar vermek için gerekli bilgileri sağlar:
- Değiştirilmiş bir sorguyla yeniden denensin mi?
- Kısmi sonuçlar kullanılsın mı?
- Başka bir alt-ajana devredilsin mi?
- Bu bölüm olmadan devam edilip boşluk not edilsin mi?

## 10.4 Nihai sentezde kapsam notları (coverage annotation)

```markdown
## Report: AI Impact on Creative Industries

### Visual Art (FULL COVERAGE)
[research results]

### Music (PARTIAL COVERAGE — search agent timeout)
[partial results]
⚠️ Note: coverage for this section is limited due to a timeout in the search agent.

### Literature (FULL COVERAGE)
[research results]
```

---

# Bölüm 11: Üretim sistemlerinde bağlam yönetimi

## 11.1 Olguları ayrı bir bloğa çıkarın

Konuşma geçmişine güvenmek yerine (özetleme sırasında bozulabilir), temel olguları yapılandırılmış bir bloğa çıkarın:

```
=== CASE FACTS (updated whenever a new fact appears) ===
Customer ID: CUST-12345
Order ID: ORD-67890
Order Date: 2025-01-15
Order Amount: $89.99
Issue: Damaged item on delivery
Customer Request: Full refund
Status: Pending manager approval
===
```

Geçmiş nasıl özetlenirse özetlensin, bu bloğu her prompt'a ekleyin.

## 11.2 Araç sonuçlarını kırpma

`lookup_order` 40+ alan döndürüyorsa ancak mevcut görev için yalnızca 5 alana ihtiyacınız varsa:

```python
# PostToolUse hook: keep only relevant fields
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

Bu, bağlamı korur ve gürültüyü azaltır.
## 11.3 Konuma Duyarlı Girdi

Kritik bilgileri lost-in-the-middle etkisini dikkate alarak yerleştirin:

```
[KEY FINDINGS — at the top]
Found 3 critical vulnerabilities...

[DETAILED RESULTS — middle]
=== File auth.ts ===
...
=== File database.ts ===
...

[ACTION ITEMS — at the end]
Priority: fix auth.ts vulnerabilities before merge.
```

## 11.4 Not Defteri (Scratchpad) Dosyaları

Uzun incelemelerde ajan, temel bulguları bir not defteri dosyasına yazabilir:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

Bağlam zayıfladığında (veya yeni bir oturumda), ajan keşfi yeniden çalıştırmak yerine not defterine başvurabilir.

## 11.5 Bağlamı Korumak İçin Alt-Ajanlara (Subagents) Delege Etme

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**Ayrı bağlam katmanı:**
Çoklu-ajan sistemlerde her alt-ajan sınırlı bir bağlam bütçesi içinde çalışır; yalnızca görevi için gerekli bilgileri alır. Koordinatör ayrı bir bağlam katmanı gibi davranır: alt-ajan çıktılarını birleştirir, genel durumu saklar ve bağlam tahsis eder. Bu, bir ajanın bağlam penceresini diğerleriyle ilgisiz bilgilerle tüketmesi anlamına gelen “bağlam sızıntısını” önler.

**Alt-ajanlar için kısıtlı bağlam bütçeleri:**
- Asgari bağlam gönderin: belirli bir görev + gerekli veriler
- Alt-ajandan ham veri dökümleri değil, yapılandırılmış sonuçlar döndürmesini isteyin
- Alt-ajanın araç setini sınırlamak için `AgentDefinition` içindeki `tools` listesini (veya `disallowedTools`) kullanın; daha az araç, daha az dikkat dağıtıcı unsur ve daha düşük bağlam maliyeti demektir

## 11.6 Yapılandırılmış Durum Kalıcılığı (State Persistence) (çökme kurtarma için)

Her ajan, durumunu bilinen bir konuma dışa aktarır:

```jsonc
// agent-state/web-search-agent.json
{
  "status": "completed",
  "queries_executed": ["AI music 2024", "AI music composition"],
  "results_count": 12,
  "key_findings": [...],
  "coverage": ["music composition", "music production"],
  "gaps": ["music distribution", "music licensing"]
}
```

Koordinatör, sürdürme sırasında bir manifest yükler:

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Bölüm 12: Köken Takibini (Provenance) Koruma

## 12.1 Atıf Kaybı Problemi

Birden çok kaynaktan gelen sonuçlar özetlenirken “iddia → kaynak” bağlantısı kaybolabilir:

```
Bad: "The AI music market is estimated at $3.2B." (No source, no year.)

Good:
{
  "claim": "The AI music market is estimated at $3.2B.",
  "source_url": "https://example.com/report",
  "source_name": "Global AI Music Report 2024",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 Çelişkili Verileri Ele Alma

İki kaynak farklı değerler verdiğinde:

```json
{
  "claim": "Share of AI-generated music on streaming platforms",
  "values": [
    {
      "value": "12%",
      "source": "Spotify Annual Report 2024",
      "date": "2024-03",
      "methodology": "Automated classification"
    },
    {
      "value": "8%",
      "source": "Music Industry Association Survey",
      "date": "2024-07",
      "methodology": "Survey of 500 labels"
    }
  ],
  "conflict_detected": true,
  "possible_explanation": "Difference in methodology and time period"
}
```

Bir değeri keyfi olarak seçmeyin. Her ikisini de atıfla koruyun ve kararı koordinatöre bırakın.

## 12.3 Doğru Yorumlama İçin Tarihleri Dahil Etme

Tarihler olmadığında, zamansal farklar yanlışlıkla çelişki gibi yorumlanabilir:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 İçerik Türüne Göre Sunma

Her şeyi tek bir formata zorlamayın:
- Finansal veriler -> tablolar
- Haber ve analiz -> düz yazı
- Teknik bulgular -> yapılandırılmış listeler
- Zaman serileri -> kronolojik sıralama

---

# Bölüm 13: Claude Code Yerleşik Araçları

## 13.1 Araç Seçimi Başvuru Tablosu

| Görev | Araç | Örnek |
|---|---|---|
| Dosyaları ad/desene göre bul | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Dosyalar içinde arama yap | **Grep** | İşlev adı, hata mesajı, import |
| Bir dosyanın tamamını oku | **Read** | Analiz için bir dosya yükle |
| Yeni bir dosya yaz | **Write** | Sıfırdan bir dosya oluştur |
| Mevcut bir dosyayı hassas biçimde düzenle | **Edit** | Benzersiz metin eşleşmesiyle belirli bir parçayı değiştir |
| Shell komutu çalıştır | **Bash** | git, npm, testleri çalıştırma, derleme |

## 13.2 Kademeli İnceleme Stratejisi

Tüm dosyaları tek seferde okumayın. Anlayışı kademeli olarak kurun:

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 Edit Yerine Read + Write Geri Dönüşü

Edit, benzersiz olmayan metin eşleşmesi nedeniyle başarısız olduğunda:
1. Read — tam dosya içeriğini yükle
2. İçeriği programatik olarak değiştir
3. Write — güncellenmiş sürümü yaz

---

# KISIM II: SINAV ALANI NOTLARI

---

# Alan 1: Ajan Mimarisi ve Orkestrasyon (27%)

## 1.1 Otonom Görev Yürütme İçin Ajan Döngülerini (Agentic Loops) Tasarlama

### Temel bilgi:
- Ajan döngüsünün yaşam döngüsü: bir Claude isteği gönderin, `stop_reason` değerini (`"tool_use"` ile `"end_turn"`) kontrol edin, araçları yürütün, sonuçları sonraki iterasyon için döndürün
- Araç sonuçları konuşma geçmişine eklenir; böylece model sonraki eyleme karar verebilir
- Model güdümlü karar alma (sonraki aracı Claude seçer) ile sabit kodlanmış karar ağaçları arasındaki fark

### Temel beceriler:
- Akış denetimi: `stop_reason = "tool_use"` olduğunda döngüye devam edin ve `"end_turn"` durumunda durun
- İterasyonlar arasında araç sonuçlarını bağlama ekleme
- Kaçınılması gereken anti-pattern'ler (kötü kalıplar): tamamlanmayı anlamak için asistan metnini ayrıştırmak, birincil durdurma mekanizması olarak keyfi iterasyon sınırları kullanmak

## 1.2 Çoklu-Ajan Sistemleri Orkestre Etme (Koordinatör–Alt-Ajan)

### Temel bilgi:
- Merkez-uç mimarisi: koordinatör, ajanlar arası tüm iletişimin, hata yönetiminin ve yönlendirmenin sahibidir
- Alt-ajanlar yalıtılmış bağlamla çalışır; koordinatörün geçmişini otomatik olarak miras almazlar
- Koordinatör sorumlulukları: görev ayrıştırma, delege etme, sonuç toplama, alt-ajanların dinamik seçimi
- Koordinatörün aşırı dar ayrıştırma yapması riski

### Temel beceriler:
- Yinelemeyi en aza indirmek için araştırma kapsamını alt-ajanlar arasında bölüştürün
- İteratif iyileştirme döngüleri uygulayın (koordinatör sentezi değerlendirir ve görevleri yeniden yönlendirir)
- Gözlemlenebilirlik için tüm iletişimi koordinatör üzerinden yönlendirin

## 1.3 Alt-Ajan Çağrılarını, Bağlam Aktarımını ve Başlatmayı Yapılandırma

### Temel bilgi:
- `Task` aracı alt-ajanları başlatır; koordinatörün `allowedTools` listesinde `"Task"` bulunmalıdır (güncel Claude Code ve Agent SDK'da `"Agent"`)
- Alt-ajan bağlamı prompt'a açıkça dahil edilmelidir; alt-ajanlar üst bağlamı miras almaz
- `AgentDefinition` yapılandırması: açıklamalar, sistem komutları (system prompts), araç kısıtları
- Alternatifleri keşfetmek için `fork_session` üzerinden oturum yönetimi

### Temel beceriler:
- Önceki ajanlardan gelen tam çıktıları alt-ajan prompt'una dahil edin
- Bağlam aktarırken veriyi meta veriden ayırmak için yapılandırılmış formatlar kullanın
- Tek bir koordinatör turunda birden fazla `Task` çağrısıyla paralel alt-ajanlar başlatın
- Koordinatör prompt'larını adım adım talimatlar yerine hedefler ve kalite ölçütleri üzerinden yazın

## 1.4 Kural Uygulatma ve Devir Kalıplarıyla Çok Adımlı İş Akışları Uygulama

### Temel bilgi:
- Bir iş akışının sıralanması için **programatik kural uygulatma** (hook'lar, ön koşullar) ile **prompt yönlendirmesi** arasındaki fark
- Deterministik garantilere ihtiyaç duyduğunuzda (ör. finansal işlemlerden önce kimlik doğrulama), prompt'lar tek başına yeterli değildir
- Eskalasyon sırasında yapılandırılmış devir protokolleri (müşteri ID'si, gerekçe, önerilen eylem)

### Temel beceriler:
- Önceki adımlar tamamlanana kadar aşağı akış çağrılarını engelleyen programatik ön koşullar (ör. `process_refund` çağrısını `get_customer` doğrulanmış bir ID döndürene kadar engelleyin)
- Çok boyutlu müşteri taleplerini ayrı maddelere ayrıştırın
- İnsana yönlendirirken yapılandırılmış özetler üretin

## 1.5 Araç Çağrılarını Yakalamak ve Veriyi Normalleştirmek İçin Agent SDK Hook'ları

### Temel bilgi:
- Araç sonuçlarını model tüketmeden önce yakalamaya yönelik hook kalıpları (ör. `PostToolUse`)
- Giden çağrıları yakalayarak uyumluluk kurallarını uygulatmak için kullanılan hook'lar (ör. belirli bir eşiğin üzerindeki iadeleri engelleyin)
- Hook'lar **deterministik garantiler** sağlar; prompt talimatları ise **olasılıksal uyum** sağlar

### Temel beceriler:
- Veri formatlarını (Unix zaman damgaları, ISO 8601, sayısal durum kodları) normalleştirmek için `PostToolUse` hook'ları
- Politika ihlali yapan eylemleri engelleyip eskalasyona yönlendiren yakalama hook'ları
- İş kuralları garantili uyum gerektirdiğinde prompt'lar yerine hook'ları seçin

## 1.6 Karmaşık İş Akışları İçin Görev Ayrıştırma Stratejileri

### Temel bilgi:
- Ara sonuçlara göre **sabit işlem hatları** (prompt zincirleme) ile **dinamik uyarlamalı ayrıştırma** arasındaki fark
- Prompt zincirleme: sıralı adımlar (her dosyayı ayrı analiz edin, ardından bir entegrasyon geçişi çalıştırın)
- Keşfedilenlere göre alt görevler üreten uyarlamalı inceleme planları

### Temel beceriler:
- Öngörülebilir çok boyutlu incelemeler için prompt zincirlemeyi; açık uçlu incelemeler için dinamik ayrıştırmayı kullanın
- Büyük kod incelemelerini dosya başına analiz ve ayrı bir çapraz dosya entegrasyon geçişi olarak bölün
- Açık uçlu görevleri ayrıştırın: önce yapıyı haritalayın, ardından önceliklendirilmiş bir plan oluşturun

## 1.7 Oturum Durumu, Sürdürme ve Çatallama

### Temel bilgi:
- Adlandırılmış oturumları sürdürmek için `--resume <session-name>`
- Paylaşılan bağlamdan bağımsız inceleme dalları oluşturmak için `fork_session`
- Oturumları sürdürürken dosya değişiklikleri hakkında ajanı bilgilendirmenin önemi
- Yapılandırılmış bir özetle yeni oturum başlatmak, eski sonuçlarla sürdürmekten daha güvenilir olabilir

### Temel beceriler:
- Adlandırılmış inceleme oturumlarını sürdürmek için `--resume` kullanın
- Yaklaşımları paralel karşılaştırmak için `fork_session` kullanın
- Sürdürme (bağlam hala güncel) ile yeni oturum başlatma (sonuçlar eski) arasında seçim yapın

---

# Alan 2: Araç Tasarımı ve MCP Entegrasyonu (18%)

## 2.1 Net Açıklamalarla Araç Arayüzleri Tasarlama

### Temel bilgi:
- Araç açıklamaları, bir LLM'in araç seçmek için kullandığı **birincil mekanizmadır**; yetersiz açıklamalar güvenilmez seçime yol açar
- Girdi formatlarını, örnek sorguları, uç durumları ve uygulanabilirlik sınırlarını dahil etmenin önemi
- Belirsiz veya örtüşen açıklamalar hatalı yönlendirmeye neden olur
- Sistem komutu ifadeleri, araçlarla istenmeyen çağrışımlar oluşturabilir

### Temel beceriler:
- Her aracı benzer alternatiflerden net biçimde ayıran açıklamalar yazın
- İşlevsel örtüşmeyi ortadan kaldırmak için araçları yeniden adlandırın (ör. `analyze_content` -> `extract_web_results`)
- Genel amaçlı araçları net giriş/çıkış sözleşmeleri olan uzmanlaşmış araçlara bölün

## 2.2 MCP Araçları İçin Yapılandırılmış Hata Yanıtları Uygulama

### Temel bilgi:
- MCP araç yanıtlarında `isError` bayrağı
- **Geçici hatalar** (zaman aşımı), **doğrulama hataları** (hatalı girdi), **iş hataları** (politika ihlalleri) ve **erişim/izin hataları** arasındaki fark
- Genel hatalar ("Operation failed") doğru kurtarma kararlarını engeller
- Yeniden denenebilir ve yeniden denenemez hatalar arasındaki fark

### Temel beceriler:
- `errorCategory` (transient/validation/permission), `isRetryable` ve insan tarafından okunabilir bir mesaj gibi yapılandırılmış meta veriler döndürün
- İş kuralı ihlalleri için net kullanıcıya yönelik açıklamalarla `retryable: false` kullanın
- Geçici arızalar için yerel kurtarmayı alt-ajanların içinde yapın; yalnızca çözemedikleri hataları üst katmana iletin
- Erişim hatalarını (yeniden deneme kararı) geçerli boş sonuçlardan (eşleşme yok) ayırt edin

## 2.3 Araçları Ajanlar Arasında Tahsis Etme ve `tool_choice` Yapılandırması

### Temel bilgi:
- Ajan başına çok fazla araç (ör. 4-5 yerine 18) araç seçimi güvenilirliğini **azaltır**
- Uzmanlık alanlarının dışında araçlara sahip ajanlar bunları yanlış kullanma eğilimindedir
- Kapsamı sınırlandırılmış araç erişimi: yalnızca rolle ilgili araçlar ve sınırlı sayıda roller arası yardımcı araç
- `tool_choice`: `"auto"`, `"any"` ve zorunlu araç seçimi (`{"type": "tool", "name": "..."}`)

### Temel beceriler:
- Her alt-ajanın araç setini rolüyle ilgili olanlarla sınırlandırın
- Genel araçları kısıtlı alternatiflerle değiştirin (ör. `fetch_url` -> `load_document`)
- Metin yanıtı yerine araç çağrısını garanti etmek için `tool_choice: "any"` kullanın
- Yürütme sırasını güvenceye almak için belirli bir aracı zorunlu kılın

## 2.4 MCP Sunucularını Claude Code ve Ajan İş Akışlarına Entegre Etme

### Temel bilgi:
- MCP sunucu kapsamı: ekipler için proje (`.mcp.json`), deneyler için kullanıcı (`~/.claude.json`)
- Gizli bilgi yönetimi için `.mcp.json` içinde ortam değişkeni ikamesi (ör. `${GITHUB_TOKEN}`)
- Bağlı tüm MCP sunucularından gelen araçlar bağlantı sırasında keşfedilir ve aynı anda kullanılabilir
- Keşif amaçlı araç çağrılarını azaltmak için “içerik katalogları” olarak MCP kaynakları (görev özetleri, veritabanı şemaları)

### Temel beceriler:
- Paylaşılan MCP sunucularını proje `.mcp.json` dosyasında ortam değişkeni tabanlı token'larla yapılandırın
- Kişisel/deneysel sunucuları `~/.claude.json` içinde tutun
- Standart entegrasyonlar için özel sunucular yerine topluluk MCP sunucularını tercih edin

## 2.5 Yerleşik Araçları (Read, Write, Edit, Bash, Grep, Glob) Seçme ve Uygulama

### Temel bilgi:
- **Grep**: dosya içeriklerinde arama yapma (işlev adları, hata mesajları, import'lar)
- **Glob**: ad/uzantı desenlerine göre dosya bulma
- **Read/Write**: tam dosya işlemleri; **Edit**: benzersiz metin eşleşmeleriyle hassas değişiklikler
- Edit, benzersiz olmayan eşleşmeler nedeniyle başarısız olursa Read + Write'a geri dönün

### Temel beceriler:
- İçerik araması için Grep'i, desenlere göre dosya keşfi için Glob'u kullanın
- Anlayışı kademeli kurun: giriş noktalarını Grep ile bulun, ardından akışları izlemek için Read kullanın
- Sarmalayıcı modüller üzerinden işlev kullanımını izleyin

---

# Alan 3: Claude Code Yapılandırması ve İş Akışları (20%)
## 3.1 CLAUDE.md'yi Hiyerarşi, Kapsam ve Modüler Organizasyonla Yapılandırma

### Temel bilgi:
- CLAUDE.md hiyerarşisi: kullanıcı düzeyi (`~/.claude/CLAUDE.md`), proje düzeyi (`.claude/CLAUDE.md` veya kök `CLAUDE.md`) ve dizin düzeyi (alt dizinlerdeki CLAUDE.md)
- Kullanıcı düzeyi ayarlar yalnızca tek bir kullanıcı için geçerlidir ve VCS üzerinden paylaşılmaz
- CLAUDE.md'yi modülerleştirmek için dış dosyalara başvurmayı sağlayan `@path` sözdizimi (ör. `@./standards/coding-style.md`)
- Monolitik bir CLAUDE.md yerine konu odaklı kural dosyaları için `.claude/rules/` dizini
- Ayar dosyalarındaki izin kuralları (`permissions.allow` / `ask` / `deny`, deny → ask → allow sırasıyla değerlendirilir) ve Claude Code hook'ları (`PreToolUse`, `PostToolUse`), CLAUDE.md'nin yalnızca rica edebildiği şeyleri zorunlu kılar

### Temel beceriler:
- Hiyerarşi sorunlarını teşhis edin (yeni bir ekip üyesi, talimatlar proje düzeyi yerine kullanıcı düzeyinde olduğu için bunları kaçırır)
- Her paketin CLAUDE.md'sinde standartları seçici olarak dahil etmek için `@path` kullanın (ör. `@./standards/testing.md`)
- Büyük CLAUDE.md'yi birden çok `.claude/rules/` dosyasına bölün (testing.md, api-conventions.md, deployment.md)
- CLAUDE.md (bir tercih), bir izin kuralı (bir yasak) ve bir hook (her seferinde çalışması gereken bir eylem) arasında seçim yapın

## 3.2 Özel Slash Komutlarını ve Skills'i Oluşturma ve Yapılandırma

### Temel bilgi:
- `.claude/commands/` içindeki **proje komutları** (VCS ile paylaşılır) ile `~/.claude/commands/` içindeki **kullanıcı komutları**
- `.claude/skills/` içindeki Skills; `SKILL.md` frontmatter alanları: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork`, skill'i ana oturumu kirletmemesi için yalıtılmış bir alt-ajan bağlamında çalıştırır
- Kişisel skill varyantları `~/.claude/skills/` altında farklı adlarla bulunabilir

### Temel beceriler:
- Tüm ekibin erişebilmesi için proje slash komutlarını `.claude/commands/` içinde saklayın
- Ayrıntılı çıktı üreten Skills'i yalıtmak için `context: fork` kullanın
- Bir skill'in hangi araçları kullanabileceğini sınırlamak için `allowed-tools` kullanın
- Geliştiricilerden gerekli parametreleri istemek için `argument-hint` kullanın

## 3.3 Koşullu Konvansiyon Yükleme İçin Yola Özgü Kuralları Kullanma

### Temel bilgi:
- `.claude/rules/` dosyaları, kuralları glob desenlerine göre etkinleştirmek için YAML frontmatter içinde `paths` içerebilir
- Yol kapsamlı kurallar, bağlam ve token tasarrufu sağlayarak eşleşen dosyalar düzenlenirken **yalnızca** o zaman yüklenir
- Konvansiyonlar çok sayıda dizine yayıldığında (ör. testler), glob tabanlı yol kuralları dizin düzeyi CLAUDE.md'ye tercih edilebilir

### Temel beceriler:
- Yalnızca eşleşen dosyalar üzerinde çalışılırken yüklenmesi için `.claude/rules/` dosyalarını `paths: ["terraform/**/*"]` ile oluşturun
- Konumdan bağımsız olarak dosya türüne göre konvansiyon uygulamak için glob desenleri (`**/*.test.tsx`) kullanın
- Konvansiyonlar kod tabanının geneline yayıldığında dizin düzeyi CLAUDE.md yerine yola özgü kuralları tercih edin

## 3.4 Planlama Modunu mu Doğrudan Yürütmeyi (Direct Execution) mi Kullanacağınıza Karar Verme

### Temel bilgi:
- **Planlama modu**: büyük değişiklikler, birden çok uygulanabilir yaklaşım ve mimari kararlar içeren karmaşık görevler için
- **Doğrudan yürütme**: basit, iyi anlaşılmış değişiklikler için (ör. tek bir doğrulama eklemek)
- Planlama modu, değişiklik yapmadan önce kod tabanının güvenli biçimde keşfedilmesini sağlar
- Explore alt-ajanı, ayrıntılı keşif çıktısını yalıtır

### Temel beceriler:
- Mimari sonuçları olan görevlerde planlama modunu kullanın (mikroservisler, 45+ dosyaya dokunan migrasyonlar)
- Net bir stack trace ve tek bir dosya içeren düzeltmelerde doğrudan yürütmeyi kullanın
- Çok aşamalı görevlerde bağlam penceresinin tükenmesini önlemek için Explore alt-ajanını kullanın
- Yaklaşımları birleştirin: keşif için planlama yapın, ardından uygulama için yürütün

## 3.5 Kademeli İyileştirme İçin İteratif Rafine Etme

### Temel bilgi:
- Somut girdi/çıktı örnekleri, beklentileri iletmenin en etkili yoludur
- **Test güdümlü iterasyon**: önce testleri yazın, ardından hatalara göre iterasyon yapın
- “Mülakat” deseni: Claude, bariz olmayan tasarım değerlendirmelerini ortaya çıkarmak için sorular sorar
- Tüm sorunları tek iletide ne zaman vereceğiniz (birbirine bağımlı) ile sırayla ne zaman vereceğiniz (bağımsız) arasındaki fark

### Temel beceriler:
- Dönüşüm gereksinimlerini netleştirmek için 2-3 somut girdi/çıktı örneği sağlayın
- Uygulamadan önce beklenen davranış, sınır durumları ve performans gereksinimlerini içeren test kümeleri oluşturun
- Tasarım boyutlarını ortaya çıkarmak için mülakat desenini kullanın (önbellek geçersizleştirme, hata modları)
- Sınır durumları için örnek girdiler ve beklenen çıktılar içeren somut test vakaları sağlayın

## 3.6 Claude Code'u CI/CD İşlem Hatlarına Entegre Etme

### Temel bilgi:
- Otomatik işlem hatlarında etkileşimsiz mod için `-p` (veya `--print`) bayrağı
- CI'da yapılandırılmış çıktı için `--output-format json` ve `--json-schema`
- CLAUDE.md, CI tarafından tetiklenen Claude Code için proje bağlamı (test standartları, inceleme ölçütleri) sağlar
- **Oturum bağlamı yalıtımı**: kodu üreten aynı oturum, onu incelemede bağımsız bir örnek kadar etkili değildir
- `--max-turns` ve `--max-budget-usd` gözetimsiz çalıştırmaları sınırlar; `--system-prompt` varsayılan prompt'u değiştirir, `--append-system-prompt` ona ekleme yapar
- `REVIEW.md`: yalnızca kod incelemesine yönelik depo talimatları, temel daldan okunur

### Temel beceriler:
- Etkileşimli girdide takılmayı önlemek için Claude Code'u CI'da `-p` ile çalıştırın
- Yapılandırılmış sonuçlar için `--output-format json` + `--json-schema` kullanın (ör. satır içi PR yorumları)
- Yeni commit'lerden sonra yeniden çalıştırırken önceki inceleme sonuçlarını dahil edin (yalnızca yeni/düzeltilmemiş sorunları raporlayın)
- Test üretim kalitesini artırmak için test standartlarını ve kullanılabilir fixture'ları CLAUDE.md'de belgeleyin
- Tekrarı önlemek ve stili tutarlı tutmak için yeni testler üretirken mevcut test dosyalarını bağlama dahil edin
- CI çalıştırmalarını `--max-turns` ve `--max-budget-usd` ile sınırlayın
- Yalnızca incelemeye özgü kuralları `REVIEW.md` dosyasına koyun, genel konvansiyonları CLAUDE.md'de tutun

---

# Alan 4: Prompt Mühendisliği ve Yapılandırılmış Çıktı (20%)

## 4.1 Doğruluğu Artırmak İçin Açık Ölçütlerle Prompt Tasarlama

### Temel bilgi:
- Açık ölçütler belirsiz talimatlardan daha etkilidir (ör. “yorumları yalnızca kodla çeliştiklerinde işaretle” ifadesi, “yorum doğruluğunu kontrol et” ifadesinden daha iyidir)
- “Daha muhafazakar ol” gibi genel yönlendirmeler, somut kategorik ölçütlerden daha kötü çalışır
- Yanlış pozitiflerin geliştirici güvenine etkisi: bazı kategorilerdeki yüksek yanlış pozitif oranları, doğru kategorilere duyulan güveni zayıflatır

### Temel beceriler:
- İnceleme ölçütlerini tanımlayın: neyin raporlanacağı (hatalar, güvenlik) ve neyin yok sayılacağı (küçük stil sorunları)
- Yanlış pozitif oranı yüksek kategorileri geçici olarak devre dışı bırakın
- Her seviye için kod örnekleriyle açık önem derecesi ölçütleri tanımlayın

## 4.2 Çıktı Tutarlılığını Artırmak İçin few-shot prompt'lama Kullanma

### Temel bilgi:
- few-shot örnekleri, tutarlı biçimlendirilmiş ve eyleme dönüştürülebilir çıktı üretmenin en etkili yöntemidir
- few-shot, belirsiz durumların nasıl ele alınacağını gösterebilir (araç seçimi, test kapsamındaki boşluklar)
- few-shot, modelin yalnızca varsayılanları tekrarlamak yerine yeni desenlere genelleme yapmasına yardımcı olur
- few-shot, çıkarma görevlerinde halüsinasyonları azaltabilir

### Temel beceriler:
- Belirsiz senaryolar için gerekçeleriyle birlikte 2-4 hedeflenmiş örnek sağlayın
- Çıktı formatını gösteren few-shot örnekleri dahil edin (konum, sorun, önem derecesi, önerilen düzeltme)
- Kabul edilebilir kod desenlerini gerçek sorunlardan ayıran örnekler sağlayın
- Farklı yapılara sahip belgelerden doğru çıkarma örnekleri sağlayın

## 4.3 `tool_use` ve JSON Şemalarıyla Yapılandırılmış Çıktıyı Zorunlu Kılma

### Temel bilgi:
- JSON Şemaları ile `tool_use`, şemaya uygun çıktıyı garanti etmenin ve JSON sözdizimi hatalarını ortadan kaldırmanın en güvenilir yoludur
- `tool_choice: "auto"` ile model metin döndürebilir; `"any"` ile bir araç çağırmak zorundadır; zorunlu seçim belirli bir aracı seçer
- Katı JSON Şemaları sözdizimi hatalarını ortadan kaldırır, ancak semantik hataları önlemez (toplamlar tutmaz; değerler yanlış alanlardadır)
- Şema tasarımı: zorunlu ve opsiyonel alanlar; genişletilebilirlik için “other” içeren enum'lar ve ayrıntı metni

### Temel beceriler:
- JSON Şemalarıyla çıkarma araçları tanımlayın ve `tool_use` sonuçlarından veri ayrıştırın
- Birden çok şema olduğunda yapılandırılmış çıktıyı garanti etmek için `tool_choice: "any"` kullanın
- Belirli bir araç çağrısını zorunlu kılın: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Değer uydurmayı önlemek için kaynak bilgi içermeyebileceğinde alanları opsiyonel/null yapılabilir tanımlayın
- Genişletilebilir kategorizasyon için `"unclear"` ve `"other"` gibi enum değerlerini ayrıntı alanlarıyla birlikte kullanın

## 4.4 Çıkarma Kalitesi İçin Doğrulama, Yeniden Deneme ve Geri Bildirim Döngüleri Uygulama

### Temel bilgi:
- Hata geri bildirimiyle yeniden deneme (retry-with-feedback): düzeltmeleri yönlendirmek için yeniden deneme prompt'una somut doğrulama hatalarını dahil edin
- Bilgi kaynakta gerçekten yoksa yeniden denemeler etkisizdir
- Geri bildirim döngüsü tasarımı: bir bulguyu tetikleyen deseni izleyin (`detected_pattern`)
- Semantik hatalar (toplamlar uzlaşmaz) ile sözdizimi hataları (`tool_use` tarafından ele alınır) arasındaki fark

### Temel beceriler:
- Orijinal belge, yanlış bir çıkarma ve belirli doğrulama hataları içeren takip prompt'ları kullanın
- Yeniden denemenin ne zaman etkisiz olacağını belirleyin (gerekli bilgi yalnızca dış bir belgededir)
- Yanlış pozitifleri analiz etmek için bulgulara `detected_pattern` alanları ekleyin
- Tutarsızlıkları tespit etmek için hem `calculated_total` hem de `stated_total` çıkararak öz düzeltme tasarlayın

## 4.5 Verimli Toplu İşleme Stratejileri Tasarlama

### Temel bilgi:
- Message Batches API: 50% tasarruf, 24 saate kadar işleme penceresi, gecikme SLA garantisi yok
- Toplu işleme, engelleyici olmayan görevler için uygundur (gecelik raporlar, denetimler); engelleyici görevler için uygun değildir (merge öncesi kontroller)
- Batch API, tek bir istek içinde çok turlu araç çağırmayı desteklemez
- `custom_id` alanları, batch'ler içinde istek/yanıt eşleştirmesi yapar

### Temel beceriler:
- Engelleyici kontroller için senkron API'yi; gecelik/haftalık iş yükleri için Batch API'yi kullanın
- Toplu gönderim temposunu SLA ihtiyaçlarına göre planlayın (ör. 24 saatlik işleme ile 30 saatlik garanti için 4 saatlik pencereler)
- Hataları, yalnızca başarısız belgeleri yeniden göndererek ele alın (`custom_id` ile tanımlanır)
- Büyük ölçekli işleme çalıştırmadan önce bir örneklem kullanarak prompt'larda iterasyon yapın

## 4.6 Çoklu Örnek ve Çok Geçişli İnceleme Mimarileri Tasarlama

### Temel bilgi:
- Öz inceleme sınırlamaları: model kendi muhakeme bağlamını korur ve kendi kararlarına meydan okuma olasılığı daha düşüktür
- Bağımsız inceleme örnekleri (üretim bağlamı olmadan), ince sorunları bulmada daha iyidir
- Çok geçişli inceleme: dikkat dağılmasını önlemek için dosya başına yerel analiz ve ardından dosyalar arası entegrasyon geçişi

### Temel beceriler:
- Değişiklikleri üretim bağlamı olmadan incelemek için ikinci, bağımsız bir Claude örneği kullanın
- Çok dosyalı incelemeleri, dosya başına geçişlere ve dosyalar arası veri akışı analizi için entegrasyon geçişlerine bölün
- İncelemeleri kalibre edilmiş biçimde yönlendirmek için öz puanlanmış güven içeren doğrulama geçişleri kullanın

---

# Alan 5: Bağlam Yönetimi ve Güvenilirlik (15%)

## 5.1 Kritik Bilgiyi Korumak İçin Konuşma Bağlamını Yönetme

### Temel bilgi:
- Kademeli özetleme riskleri: sayısal değerler, yüzdeler ve tarihler belirsiz özetlere sıkışır
- Lost-in-the-middle etkisi: modeller uzun girdilerin başlangıcını ve sonunu güvenilir biçimde işler, ancak ortadaki bulguları kaçırabilir
- Araç çıktıları, alaka düzeylerine kıyasla bağlamda orantısız biçimde birikebilir (5 alan gerekirken 40+ alan)
- Sonraki API isteklerinde tam konuşma geçmişini göndermenin önemi
- Konuşma geçmişi ve getirilen sonuçlar üzerinde kayan pencereler: son turları tam olarak tutun, eskileri özetleyin veya çıkarın
- Araç tanımları da bağlamda yer kaplar: her aracın adı, açıklaması ve şeması her istekle birlikte gönderilir

### Temel beceriler:
- İşlemsel olguları, özetlenmiş geçmişin dışında kalıcı bir “vaka olguları” bloğuna çıkarın
- Ayrıntılı araç çıktılarını ilgili alanlara indirgeyin
- Temel bulguları, açık bölüm başlıklarıyla toplulaştırılmış verinin başına yerleştirin
- Alt-ajanların yapılandırılmış çıktılara metadata (tarihler, kaynaklar) eklemesini zorunlu kılın
- Bağlamdan tasarruf etmek ve araç seçimini iyileştirmek için bir ajana yalnızca görevinin gerektirdiği araçları verin

## 5.2 Etkili Eskalasyon Desenleri Tasarlama ve Belirsizliği Çözme

### Temel bilgi:
- Uygun eskalasyon tetikleyicileri: açık insan talebi, politika boşlukları/istisnaları, ilerleme kaydedememe
- Anında eskalasyon (açık talep) ile çözmeye çalışma (ajan kapsamı içinde) arasındaki fark
- Duygu analizi ve modelin kendi güven derecelendirmeleri, vaka karmaşıklığı için güvenilmez göstergelerdir
- Birden çok müşteri eşleşmesi, sezgisel tahmin değil ek tanımlayıcılar istemeyi gerektirir

### Temel beceriler:
- Sistem komutunda few-shot örnekleriyle açık eskalasyon ölçütleri tanımlayın
- Bir insan talep eden açık istekleri ek araştırma yapmadan hemen yerine getirin
- Politika belirli bir istek için belirsiz veya sessiz kaldığında insana yönlendirin
- Araç sonuçları birden çok eşleşme içerdiğinde ek tanımlayıcılar isteyin

## 5.3 Çoklu-Ajan Sistemlerde Hata Yayılımı (Error Propagation) Stratejileri Uygulama

### Temel bilgi:
- Yapılandırılmış hata bağlamı (hata türü, sorgu, kısmi sonuçlar, alternatifler), koordinatörün daha akıllı toparlanmasını sağlar
- Erişim hatalarını (zaman aşımları yeniden deneme kararı gerektirir), geçerli boş sonuçlardan (eşleşme yok) ayırın
- Genel hata durumları (“arama kullanılamıyor”), değerli bağlamı koordinatörden gizler
- Tek bir hata nedeniyle sessizce bastırma veya tüm iş akışını durdurma, ikisi de anti-pattern'lerdir (kötü kalıplardır)

### Temel beceriler:
- Yapılandırılmış hata bağlamı döndürün: hata türü, neyin denendiği, kısmi sonuçlar, olası alternatifler
- Erişim hatalarını geçerli boş sonuçlardan ayırın
- Geçici hatalarda alt-ajanlarda yerel toparlanma yapın; yalnızca kurtarılamayan hataları kısmi sonuçlarla birlikte yayın
- Sentezde kapsam notu ekleyin: nelerin iyi desteklendiği ve boşlukların nerede kaldığı

## 5.4 Büyük Kod Tabanlarını İncelerken Bağlamı Verimli Yönetme

### Temel bilgi:
- Uzun oturumlarda bağlam zayıflaması: model, belirli sınıflar yerine “tipik desenlere” atıf yaparak kararsız yanıtlar üretmeye başlar
- Not defteri dosyaları, temel bulguları bağlam sınırları boyunca korur
- Alt-ajanlara delege etmek, ayrıntılı keşif çıktısını yalıtır
- Yapılandırılmış durum kalıcılığı, çökme kurtarma sağlar

### Temel beceriler:
- Üst düzey koordinasyonu ana ajanda tutarken belirli sorular için alt-ajanlar başlatın
- Temel bulguları saklamak ve daha sonra başvurmak için not defteri dosyaları kullanın
- Sonraki aşama alt-ajanlarını başlatmadan önce temel bulguları özetleyin
- Uzun incelemeler sırasında bağlam kullanımını azaltmak için `/compact` kullanın

## 5.5 İnsan Gözetimi ve Güven Kalibrasyonu ile İş Akışları Tasarlama

### Temel bilgi:
- Toplu metrikler (ör. 97% genel doğruluk), belirli belge türleri veya alanlardaki zayıf performansı maskeleyebilir
- Katmanlı rastgele örnekleme, yüksek güven skorlu çıkarmalardaki hata oranlarını ölçer
- Etiketli doğrulama kümeleri kullanarak alan düzeyinde güven kalibrasyonu
- Otomasyondan önce doğruluğu belge türüne ve alan segmentine göre doğrulayın

### Temel beceriler:
- Yeni hata desenlerini tespit etmek için katmanlı rastgele örnekleme uygulayın
- Kararlı performansı doğrulamak için doğruluğu belge türüne ve alana göre analiz edin
- Alan düzeyinde güven skorları üretin ve etiketli veriler kullanarak inceleme eşiklerini kalibre edin
- Düşük güven skorlu veya kaynağı belirsiz çıkarmaları insan incelemesine yönlendirin

## 5.6 Çok Kaynaklı Sentezde Köken Takibini Koruma ve Belirsizliği Ele Alma

### Temel bilgi:
- “İddia → kaynak” eşlemeleri korunmadığında özetleme sırasında atıf kaybolur
- Yapılandırılmış eşlemeler toplulaştırma sırasında korunmalıdır
- Çelişen istatistikleri, keyfi olarak tek bir değer seçmek yerine atıfla birlikte çelişki notu ekleyerek ele alın
- Zamansal farkları çelişki olarak yanlış okumamak için yayınlanma/toplanma tarihlerini dahil edin

### Temel beceriler:
- Alt-ajanların “iddia → kaynak” eşlemeleri (URL, belge adı, alıntılar) üretmesini zorunlu kılın
- Raporları, kararlı bulguları tartışmalı olanlardan ayıracak şekilde yapılandırın
- Çelişen değerleri notlarla koruyun ve uzlaştırma için koordinatöre aktarın
- Doğru zamansal yorumlama için yayın tarihlerini dahil edin
- İçeriği türüne göre sunun: finansal verileri tablo, haberleri düz yazı, teknik bulguları yapılandırılmış liste olarak

---

# Uygulamalı Alıştırmalar

## Alıştırma 1: Eskalasyon Mantığına Sahip Çok Araçlı Ajan

**Hedef:** Araç entegrasyonu, yapılandırılmış hata yönetimi ve eskalasyon içeren bir ajan döngüsü tasarlayın.

**Adımlar:**
1. Ayrıntılı açıklamalara sahip 3–4 MCP aracı tanımlayın (araç seçimini test etmek için iki benzer araç dahil edin)
2. `stop_reason` değerini (`"tool_use"` / `"end_turn"`) kontrol eden bir ajan döngüsü uygulayın
3. Yapılandırılmış hata yanıtları ekleyin: `errorCategory`, `isRetryable`, açıklama
4. Bir eşik üzerindeki operasyonları engelleyen ve eskalasyona yönlendiren bir interceptor hook'u uygulayın
5. Çok yönlü isteklerle test edin

**Alanlar:** 1 (Ajan mimarisi), 2 (Araçlar ve MCP), 5 (Bağlam ve güvenilirlik)

---

## Alıştırma 2: Ekip Geliştirme İçin Claude Code'u Yapılandırma

**Hedef:** CLAUDE.md, özel komutlar, yola özgü kurallar ve MCP sunucuları yapılandırın.

**Adımlar:**
1. Evrensel standartlara sahip proje düzeyinde bir CLAUDE.md oluşturun
2. Farklı kod alanları için YAML frontmatter içeren `.claude/rules/` dosyaları oluşturun (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. `.claude/skills/` altında `context: fork` ve `allowed-tools` içeren bir proje skill'i oluşturun
4. Ortam değişkenleriyle birlikte `.mcp.json` içinde bir MCP sunucusu + `~/.claude.json` içinde kişisel bir geçersiz kılma yapılandırın
5. Farklı karmaşıklıktaki görevlerde planlama modu ile doğrudan yürütmeyi test edin

**Alanlar:** 3 (Claude Code yapılandırması), 2 (Araçlar ve MCP)

---

## Alıştırma 3: Yapılandırılmış Veri Çıkarma İşlem Hattı

**Hedef:** JSON şemaları, yapılandırılmış çıktı için `tool_use`, doğrulama/yeniden deneme döngüleri, toplu işleme.

**Adımlar:**
1. JSON şemasıyla bir çıkarım aracı tanımlayın (zorunlu/isteğe bağlı alanlar, "other" içeren enum'lar, nullable alanlar)
2. Bir doğrulama döngüsü oluşturun: hata durumunda belge, hatalı çıkarım ve belirli doğrulama hatasıyla yeniden deneyin
3. Farklı yapılara sahip belgeler için few-shot örnekler ekleyin
4. Message Batches API üzerinden toplu işleme kullanın: 100 belge, hataları `custom_id` ile ele alın
5. İnsanlara yönlendirin: alan düzeyinde güven skorları, belge türü analizi

**Alanlar:** 4 (Prompt mühendisliği), 5 (Bağlam ve güvenilirlik)

---

## Alıştırma 4: Çoklu-Ajan Araştırma İşlem Hattı Tasarlama ve Hata Ayıklama

**Hedef:** Alt-ajan orkestrasyonu, bağlam aktarımı, hata yayılımı, kaynak takibiyle sentez.

**Adımlar:**
1. 2+ alt-ajana sahip bir koordinatör (`allowedTools` içinde `"Agent"` yer alır, sınav kılavuzunda adı `"Task"`; bağlam prompt'larda açıkça aktarılır)
2. Tek bir yanıtta birden fazla `Task` çağrısı üzerinden alt-ajanları paralel çalıştırın
3. Yapılandırılmış alt-ajan çıktısını zorunlu kılın: iddia, alıntı, kaynak URL'si, yayın tarihi
4. Bir alt-ajan zaman aşımını simüle edin: koordinatöre yapılandırılmış hata bağlamı döndürün ve kısmi sonuçlarla devam edin
5. Çelişkili verilerle test edin: her iki değeri de atıfla koruyun; doğrulanmış bulguları tartışmalı bulgulardan ayırın

**Alanlar:** 1 (Ajan mimarisi), 2 (Araçlar ve MCP), 5 (Bağlam ve güvenilirlik)

---

# Ek: Teknolojiler ve Kavramlar

| Teknoloji | Temel yönler |
|---|---|
| **Claude Agent SDK** | AgentDefinition, ajan döngüleri, `stop_reason`, hook'lar (PostToolUse), Task (artık Agent aracı) üzerinden alt-ajan başlatma, `allowedTools` |
| **Model Context Protocol (MCP)** | MCP sunucuları, araçlar, kaynaklar, `isError`, araç açıklamaları, `.mcp.json`, ortam değişkenleri |
| **Claude Code** | CLAUDE.md hiyerarşisi, glob kalıplarıyla `.claude/rules/`, `.claude/commands/`, SKILL.md ile `.claude/skills/`, planlama modu, `/compact`, `--resume`, `fork_session`, izin kuralları, ayarlardaki hook'lar, `REVIEW.md` |
| **Claude Code CLI** | Etkileşimsiz mod için `-p` / `--print`, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | JSON şemalarıyla `tool_use`, `tool_choice` ("auto"/"any"/forced/"none"), `stop_reason`, `max_tokens`, sistem komutları |
| **Message Batches API** | 50% tasarruf, 24 saate kadar pencere, `custom_id`, çok turlu araç çağırma yok |
| **JSON Schema** | Zorunlu vs isteğe bağlı, nullable alanlar, enum türleri, "other" + ayrıntı, katı mod |
| **Pydantic** | Şema doğrulama, semantik hatalar, doğrulama/yeniden deneme döngüleri |
| **Yerleşik araçlar** | Read, Write, Edit, Bash, Grep, Glob — amaç ve seçim kriterleri |
| **Few-shot prompting** | Belirsiz durumlar için hedeflenmiş örnekler, yeni kalıplara genelleme |
| **Prompt zincirleme** | Odaklanmış geçişlere ardışık ayrıştırma |
| **Bağlam penceresi** | Token bütçeleri, kademeli özetleme, "lost in the middle", not defteri dosyaları, kayan pencereler, araç tanımlarının boyutu |
| **Oturum yönetimi** | Sürdürme, `fork_session`, adlandırılmış oturumlar, bağlam izolasyonu |
| **Güven kalibrasyonu** | Alan düzeyinde puanlama, etiketli kümelerde kalibrasyon, katmanlı örnekleme |

---

# Kapsam Dışı Konular

Aşağıdaki ilişkili konular sınavda yer **ALMAYACAKTIR**:

- Claude modellerine fine-tuning yapmak veya özel modeller eğitmek
- Claude API kimlik doğrulaması, faturalandırma veya hesap yönetimi
- Belirli programlama dilleri veya framework'lerde ayrıntılı uygulama (araç/şema yapılandırması için gerekenin ötesinde)
- MCP sunucularını dağıtma veya barındırma (altyapı, ağ, konteyner orkestrasyonu)
- Claude'un iç mimarisi, eğitim süreci veya model ağırlıkları
- Constitutional AI, RLHF veya güvenlik eğitimi metodolojileri
- Embedding modelleri veya vektör veritabanı uygulama ayrıntıları
- Bilgisayar kullanımı (tarayıcı otomasyonu, masaüstü etkileşimi)
- Görüntü analizi yetenekleri (Vision)
- Streaming API veya server-sent events
- Hız sınırlama, kotalar veya ayrıntılı API maliyet hesaplamaları
- OAuth, API anahtarı rotasyonu veya kimlik doğrulama protokolü ayrıntıları
- Bulut sağlayıcısına özgü yapılandırmalar (AWS, GCP, Azure)
- Performans benchmark'ları veya model karşılaştırma metrikleri
- Prompt önbelleğe alma uygulama ayrıntıları (var olduğunu bilmenin ötesinde)
- Token sayma algoritmaları veya tokenizasyon ayrıntıları

---

# Hazırlık Önerileri

1. **Claude Agent SDK ile bir ajan oluşturun** — araç çağırma, hata yönetimi ve oturum yönetimi içeren eksiksiz bir ajan döngüsü uygulayın. Alt-ajanlar ve açık bağlam aktarımı üzerinde pratik yapın.

2. **Claude Code'u gerçek bir proje için yapılandırın** — CLAUDE.md hiyerarşisini, `.claude/rules/` içinde yola özgü kuralları, `context: fork` ve `allowed-tools` içeren skills'i ve MCP sunucusu entegrasyonunu kullanın.

3. **MCP araçları tasarlayıp test edin** — benzer araçları ayırt eden açıklamalar yazın, kategoriler ve yeniden deneme bayrakları içeren yapılandırılmış hatalar döndürün ve belirsiz kullanıcı isteklerine karşı test edin.

4. **Bir veri çıkarma işlem hattı oluşturun** — JSON şemalarıyla `tool_use`, doğrulama/yeniden deneme döngüleri, isteğe bağlı/nullable alanlar ve Message Batches API üzerinden toplu işleme kullanın.

5. **Prompt mühendisliği pratiği yapın** — belirsiz senaryolar için few-shot örnekler, açık inceleme kriterleri ve büyük kod incelemeleri için çok geçişli mimariler ekleyin.

6. **Bağlam yönetimi kalıplarını çalışın** — ayrıntılı çıktılardan olguları çıkarın, not defteri dosyaları kullanın ve bağlam sınırlarını yönetmek için keşfi alt-ajanlara delege edin.

7. **Eskalasyonu ve human-in-the-loop yaklaşımını anlayın** — ne zaman insana yönlendirmek gerektiğini (politika boşlukları, açık kullanıcı isteği, ilerleme sağlayamama) ve güvene dayalı yönlendirme iş akışlarını öğrenin.

8. **Gerçek sınavdan önce bir deneme sınavı çözün**. Aynı senaryoları ve formatı kullanır.

---

<!-- claude-guides-cta -->
> **Çevrimiçi pratik yapın:** beş Claude sertifikasının tamamı için ücretsiz alıştırma soruları ve süreli sınavlar: [claude-guides.com](https://claude-guides.com/tr/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_tr)
