# AI 05: Large Language Models and Transformers

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Advanced · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Advanced |
| Estimated duration | 5-6 weeks, 7-9 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, PyTorch, Hugging Face Transformers, the Anthropic Python SDK, Ollama |
| Prerequisites | AI 04 |
| Module project | Document intelligence tool: structured extraction from business documents with evaluation and cost reporting |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 05 explains how large language models work and how to use them well. The first third builds the transformer from the attention mechanism of AI 04 up to a small working GPT, so that students understand tokens, context and generation from the inside. The rest of the module is practical: choosing models, calling APIs, prompting, structured outputs, reasoning, multimodal input, running open-weight models, fine-tuning trade-offs, long context and caching, and the failure modes every LLM application must handle.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Explain the transformer architecture, tokenisation and positional information.
2. Implement and train a small character-level GPT and generate text from it.
3. Explain pre-training, scaling, instruction tuning and preference training.
4. Explain decoding strategies and their effect on output.
5. Choose between hosted and open-weight models using quality, cost, latency, privacy and licensing criteria.
6. Build multi-turn, streaming and structured-output applications with an LLM API, and handle stop reasons.
7. Use reasoning effort, multimodal input, long context and prompt caching appropriately.
8. Decide between prompting, retrieval and fine-tuning for a requirement.
9. Identify LLM failure modes and apply basic mitigations.

## 3. Lesson plan

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | From Attention to the Transformer | Architecture · 40-50 minutes | `AI_LLM_ARCH_01` |
| 02 | Tokenisation in Depth | Architecture · 45-55 minutes | `AI_LLM_ARCH_01` |
| 03 | Positional Information | Architecture · 35-45 minutes | `AI_LLM_ARCH_01` |
| 04 | The Transformer Block | Architecture · 55-65 minutes | `AI_LLM_ARCH_01` |
| 05 | Building a Tiny GPT | Architecture · 75-90 minutes | `AI_LLM_ARCH_01` |
| 06 | Pre-training, Data and Scale | Architecture · 40-50 minutes | `AI_LLM_ARCH_01` |
| 07 | Decoding Strategies | Architecture · 45-55 minutes | `AI_LLM_ARCH_01` |
| 08 | Instruction Tuning and Alignment | Architecture · 40-50 minutes | `AI_LLM_ARCH_01` |
| 09 | The Model Landscape and Model Selection | Applications · 45-55 minutes | `AI_LLM_API_01` |
| 10 | Working with LLM APIs | Applications · 55-65 minutes | `AI_LLM_API_01` |
| 11 | Streaming, Token Counting and Cost | Applications · 45-55 minutes | `AI_LLM_API_01` |
| 12 | Prompt Engineering Patterns | Applications · 60-70 minutes | `AI_LLM_API_01` |
| 13 | Structured Outputs | Applications · 55-65 minutes | `AI_LLM_API_01` |
| 14 | Reasoning Models and Effort | Applications · 45-55 minutes | `AI_LLM_API_01` |
| 15 | Multimodal Inputs: Images and Documents | Applications · 45-55 minutes | `AI_LLM_API_01` |
| 16 | Running Open-Weight Models Locally | Open models · 50-60 minutes | `AI_LLM_OPEN_01` |
| 17 | Fine-Tuning, Prompting or Retrieval | Open models · 50-60 minutes | `AI_LLM_OPEN_01` |
| 18 | Long Context and Prompt Caching | Applications · 45-55 minutes | `AI_LLM_API_01` |
| 19 | LLM Failure Modes | Risk · 50-60 minutes | `AI_LLM_RISK_01` |
| 20 | Module Project Workshop: Document Intelligence Tool | Project · 90 minutes plus independent work | `AI_LLM_API_01` |

## 4. Detailed instructional design

### Lesson 01: From Attention to the Transformer

*Architecture · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Describe the transformer's overall structure.
- Distinguish encoder-only, decoder-only and encoder-decoder models.
- Explain why transformers replaced recurrent networks for language.

#### Narration script

In 2017, the paper "Attention Is All You Need" introduced the transformer: a network built from attention and simple feed-forward layers, with no recurrence.

Because attention connects every position directly, transformers capture long-range relationships and process all positions in parallel during training. That made it practical to train on enormous datasets.

There are three families. Encoder-only models, such as BERT, read the whole input and are used for classification and embeddings. Decoder-only models, such as GPT-style chat models, generate text one token at a time with a causal mask. Encoder-decoder models, such as T5, map an input sequence to an output sequence, as in translation.

Today's chat and coding assistants are decoder-only transformers. In this module you will build a small one.

#### Visual direction

- Timeline from RNN to attention to the transformer paper to modern LLMs.
- Three model families drawn side by side with arrows showing which tokens each position can see.
- Parallel processing of all positions in a transformer contrasted with step-by-step RNN processing.

#### Demonstration

Load three small models from Hugging Face (an encoder, a decoder and an encoder-decoder), print their configurations and use each for its typical task: sentence embedding, text continuation and translation.

#### Practical exercise

For six tasks (sentiment classification, document search, chat, summarisation, translation, code completion), choose a model family and justify each choice in one sentence.

#### Knowledge check

1. Which transformer family do modern chat assistants use?

2. Why can transformers be trained more efficiently than RNNs?

3. What is an encoder-only model typically used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Decoder-only.
2. Attention processes all positions of a sequence in parallel instead of one step at a time.
3. Understanding tasks such as classification and producing embeddings.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student matches tasks to model families with correct reasoning.

### Lesson 02: Tokenisation in Depth

*Architecture · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain byte-pair encoding.
- Inspect how text is split into tokens.
- Explain how tokenisation affects cost, context and behaviour across languages.

#### Narration script

Models do not see characters or words. They see tokens, integers that each stand for a piece of text.

Byte-pair encoding, BPE, builds a vocabulary by starting from single bytes and repeatedly merging the most frequent adjacent pair into a new token. Common words become single tokens. Rare words are split into pieces.

Tokenisation has practical consequences. Costs and context limits are counted in tokens. Languages under-represented in the tokeniser's training data, including many African languages, often need more tokens for the same meaning, which costs more and uses more context.

Tokenisation also explains some odd behaviours, such as difficulty counting letters in a word: the model sees the word as one or two tokens, not as letters.

#### Visual direction

- BPE merges animated on a small corpus, with the vocabulary growing.
- The same sentence in English, Afrikaans and isiXhosa with token counts compared.
- A word split into tokens, with letter boundaries hidden inside them.

#### Demonstration

```python
from collections import Counter

def bpe_merges(words, n_merges):
    corpus = [list(w) + ["</w>"] for w in words]
    merges = []
    for _ in range(n_merges):
        pairs = Counter(p for w in corpus for p in zip(w, w[1:]))
        if not pairs:
            break
        best = max(pairs, key=pairs.get)
        merges.append(best)
        new = []
        for w in corpus:
            out, i = [], 0
            while i < len(w):
                if i < len(w) - 1 and (w[i], w[i + 1]) == best:
                    out.append(w[i] + w[i + 1]); i += 2
                else:
                    out.append(w[i]); i += 1
            new.append(out)
        corpus = new
    return merges, corpus

merges, corpus = bpe_merges(["lower", "lowest", "newer", "newest", "low", "low"], 6)
print(merges)
print(corpus)
```

#### Practical exercise

Count tokens for a 300-word customer letter in English, Afrikaans and isiZulu using a real tokeniser, then estimate the monthly cost difference for 10,000 such letters at a given price per million tokens.

#### Knowledge check

1. How does byte-pair encoding build its vocabulary?

2. Why can the same message cost more in some languages?

3. Why do LLMs sometimes struggle to count letters in a word?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It starts from bytes or characters and repeatedly merges the most frequent adjacent pair into a new token.
2. Languages that were less common in the tokeniser's training data are split into more tokens, and cost is charged per token.
3. They process tokens, which can contain several letters, so individual letters are not directly visible.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student implements BPE merges and quantifies tokenisation effects on cost.

### Lesson 03: Positional Information

*Architecture · 35-45 minutes*

#### Learning objectives

Students should be able to:

- Explain why attention needs positional information.
- Compare learned, sinusoidal and rotary position encodings.
- Relate positional methods to context length.

#### Narration script

Attention on its own has no sense of order. Without extra information, "dog bites man" and "man bites dog" look the same to it.

The original transformer added sinusoidal position encodings, patterns of sine and cosine waves, to the token embeddings. Many models instead learn a position embedding for each position up to a maximum length.

Most current LLMs use rotary position embeddings, RoPE, which rotate query and key vectors by an angle that depends on position. The attention score then depends on the relative distance between tokens, which helps models handle long contexts and can be extended beyond the training length.

For you as an engineer, the takeaway is that context length is a design property of the model, and quality can fall for information placed in the middle of very long inputs. Test long-context behaviour rather than assuming it.

#### Visual direction

- Two shuffled sentences producing identical attention without positions.
- Sinusoidal encoding heat map across positions and dimensions.
- Rotary embedding drawn as vectors rotating by position.

#### Demonstration

```python
import torch

def sinusoidal(n_pos, dim):
    pos = torch.arange(n_pos).unsqueeze(1)
    i = torch.arange(0, dim, 2)
    angles = pos / (10000 ** (i / dim))
    pe = torch.zeros(n_pos, dim)
    pe[:, 0::2], pe[:, 1::2] = torch.sin(angles), torch.cos(angles)
    return pe

pe = sinusoidal(50, 16)
print(pe.shape)
sim = torch.nn.functional.cosine_similarity(pe[10:11], pe, dim=1)
print(sim[[9, 10, 11, 30]].round(decimals=3))   # nearby positions are more similar
```

#### Practical exercise

Write a short explanation, with a diagram, of why "lost in the middle" effects matter for an application that answers questions from 100-page contracts, and how you would test for them.

#### Knowledge check

1. Why does a transformer need positional information?

2. What does rotary position embedding encode?

3. Why test long-context behaviour explicitly?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Attention treats its input as a set, so without positions it cannot distinguish different word orders.
2. Position by rotating query and key vectors, so attention scores depend on relative distance between tokens.
3. Models can perform worse on information placed in the middle of long inputs, even within their context limit.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student explains positional encoding and designs a long-context test.

### Lesson 04: The Transformer Block

*Architecture · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Describe multi-head attention, the feed-forward network, residual connections and layer normalisation.
- Implement a transformer block in PyTorch.
- Explain how stacking blocks builds representations.

#### Narration script

A decoder transformer is a stack of identical blocks. Each block has two parts: causal multi-head self-attention, which mixes information between positions, and a feed-forward network, which processes each position independently.

Multi-head attention runs several attention operations in parallel on smaller projections, so different heads can track different relationships, such as syntax in one head and references in another.

Each part is wrapped in a residual connection, which adds the input back to the output, and preceded by layer normalisation. Residuals let gradients flow through very deep stacks.

Stacking dozens of blocks lets the model build increasingly abstract representations of each token in context.

#### Visual direction

- Block diagram: LayerNorm, multi-head attention, add, LayerNorm, feed-forward, add.
- Multiple heads attending to different words in the same sentence.
- A tower of blocks with a token's representation changing as it rises.

#### Demonstration

```python
import torch
from torch import nn

class Block(nn.Module):
    def __init__(self, dim, n_heads, dropout=0.1):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(dim), nn.LayerNorm(dim)
        self.attn = nn.MultiheadAttention(dim, n_heads, dropout=dropout, batch_first=True)
        self.ff = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim), nn.Dropout(dropout))

    def forward(self, x):
        n = x.size(1)
        mask = torch.triu(torch.ones(n, n, dtype=torch.bool, device=x.device), diagonal=1)
        h = self.ln1(x)
        x = x + self.attn(h, h, h, attn_mask=mask, need_weights=False)[0]
        return x + self.ff(self.ln2(x))

block = Block(dim=64, n_heads=4)
print(block(torch.randn(2, 10, 64)).shape)    # torch.Size([2, 10, 64])
```

#### Practical exercise

Calculate the parameter count of one block with dimension 768 and 12 heads, then confirm it in code. Estimate the parameters of a 12-block model with a 50,000-token vocabulary.

#### Knowledge check

1. What are the two main sub-layers of a transformer block?

2. What is the purpose of residual connections?

3. Why use multiple attention heads?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Multi-head self-attention and a position-wise feed-forward network.
2. They add the input to each sub-layer's output, which preserves information and lets gradients flow through deep stacks.
3. Different heads can focus on different kinds of relationships between tokens.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student implements a transformer block and calculates its parameter count.

### Lesson 05: Building a Tiny GPT

*Architecture · 75-90 minutes*

#### Learning objectives

Students should be able to:

- Assemble embeddings, blocks and an output head into a decoder model.
- Train it on next-character prediction.
- Generate text autoregressively.

#### Narration script

You now have every piece needed to build a small GPT. Token embeddings turn character IDs into vectors, learned position embeddings add order, a stack of blocks processes the sequence and a final linear layer predicts the next token at every position.

Training uses the same cross-entropy loss from AI 02. For each position, the target is simply the next character in the text, so any text becomes training data without labelling.

Generation is a loop: feed the context, take the prediction for the last position, sample a token, append it and repeat.

The output of a tiny model trained for a few minutes will look like the style of the training text without making much sense. That is the right result. The same recipe, scaled up by many orders of magnitude, produces modern LLMs.

#### Visual direction

- Architecture diagram: character IDs, embeddings plus positions, blocks, linear head, next-character probabilities.
- Training text shifted by one position to create input and target pairs.
- Generated text improving over training steps, from random characters to word-like output.

#### Demonstration

```python
import torch
from torch import nn

text = "the bakery sells bread and buns. the bakery opens early. " * 40
chars = sorted(set(text)); stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in text])
ctx, dim, vocab = 32, 64, len(chars)

class TinyGPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok, self.pos = nn.Embedding(vocab, dim), nn.Embedding(ctx, dim)
        layer = nn.TransformerEncoderLayer(dim, 4, 4 * dim, dropout=0.0, batch_first=True, norm_first=True)
        self.blocks = nn.TransformerEncoder(layer, num_layers=2)
        self.head = nn.Linear(dim, vocab)

    def forward(self, idx):
        n = idx.size(1)
        mask = nn.Transformer.generate_square_subsequent_mask(n)
        x = self.tok(idx) + self.pos(torch.arange(n))
        return self.head(self.blocks(x, mask=mask, is_causal=True))

torch.manual_seed(0)
model = TinyGPT(); opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
for step in range(300):
    ix = torch.randint(0, len(data) - ctx - 1, (32,))
    xb = torch.stack([data[i:i + ctx] for i in ix]); yb = torch.stack([data[i + 1:i + ctx + 1] for i in ix])
    loss = nn.functional.cross_entropy(model(xb).reshape(-1, vocab), yb.reshape(-1))
    opt.zero_grad(); loss.backward(); opt.step()
print("loss", round(loss.item(), 3))

idx = torch.tensor([[stoi["t"]]])
model.eval()
with torch.no_grad():
    for _ in range(60):
        probs = model(idx[:, -ctx:])[:, -1].softmax(-1)
        idx = torch.cat([idx, torch.multinomial(probs, 1)], dim=1)
print("".join(chars[i] for i in idx[0].tolist()))
```

#### Practical exercise

Train TinyGPT on a public-domain text of your choice for 2,000 steps, plot training and validation loss and include three generated samples at different training stages.

#### Knowledge check

1. What is the training target at each position in a GPT?

2. Why does next-token prediction not need manually labelled data?

3. Describe the generation loop.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The next token in the sequence.
2. The text itself provides the targets, because each next token is already known.
3. Feed the current context, take the distribution for the last position, choose a token, append it and repeat.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student trains a small GPT, reports loss curves and generates text.

### Lesson 06: Pre-training, Data and Scale

*Architecture · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Describe the pre-training process and its data.
- Explain scaling laws at a high level.
- Explain knowledge cutoffs and data contamination.

#### Narration script

Pre-training runs the next-token objective over trillions of tokens of text and code, filtered for quality, deduplicated and cleaned of harmful content where possible.

Research on scaling laws found that loss falls predictably as model size, data and compute grow together. That predictability is why organisations invest heavily in larger training runs.

A model only knows what was in its training data, up to a knowledge cutoff date. Events after the cutoff, and private information such as your company's policies, are unknown unless you supply them in the prompt. That is the motivation for retrieval in AI 07.

Benchmark results can be inflated if test questions leaked into the training data, known as contamination. Always evaluate on your own tasks.

#### Visual direction

- Data pipeline: crawl, filter, deduplicate, mix, tokenise, train.
- Log-log plot of loss falling as compute increases.
- Timeline with a knowledge cutoff marker and later events greyed out.

#### Demonstration

Compare a model's answers about a recent event and about a fictional company policy with and without the relevant text in the prompt.

#### Practical exercise

Write an evaluation note explaining why a public benchmark score is not sufficient to choose a model for summarising South African municipal bylaws, and propose a better evaluation.

#### Knowledge check

1. What is a knowledge cutoff?

2. What do scaling laws describe?

3. What is benchmark contamination?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The date after which a model has no information from its training data.
2. The predictable relationship between model performance and increases in model size, data and compute.
3. When benchmark test items appear in training data, inflating scores.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student explains pre-training limits and proposes task-specific evaluation.

### Lesson 07: Decoding Strategies

*Architecture · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Compare greedy decoding, temperature sampling, top-k and top-p.
- Implement decoding strategies on model logits.
- Explain how providers control sampling for hosted models.

#### Narration script

At each step the model produces a probability distribution over the vocabulary. The decoding strategy decides which token to pick.

Greedy decoding always picks the most likely token. It is deterministic but can become repetitive. Temperature rescales logits before softmax: below one sharpens the distribution, above one flattens it. Top-k keeps only the k most likely tokens; top-p, or nucleus sampling, keeps the smallest set whose probabilities sum to p.

With open-weight models you control these settings yourself. Hosted APIs increasingly manage sampling on the server and remove these parameters for current models, so check the documentation for the model you use. Design applications so that correctness does not depend on getting the same output twice.

For consistency, rely on clear instructions, examples and structured outputs rather than sampling settings.

#### Visual direction

- A probability bar chart reshaped by different temperatures.
- Top-k and top-p cut-offs drawn on the same sorted distribution.
- Repetitive greedy output beside more varied sampled output.

#### Demonstration

```python
import torch

def sample(logits, temperature=1.0, top_k=None, top_p=None):
    if temperature == 0:
        return int(logits.argmax())
    logits = logits / temperature
    if top_k is not None:
        cutoff = torch.topk(logits, top_k).values[-1]
        logits = logits.masked_fill(logits < cutoff, float("-inf"))
    probs = logits.softmax(-1)
    if top_p is not None:
        sorted_p, order = probs.sort(descending=True)
        keep = sorted_p.cumsum(0) - sorted_p < top_p
        mask = torch.zeros_like(probs, dtype=torch.bool); mask[order[keep]] = True
        probs = torch.where(mask, probs, torch.zeros_like(probs)); probs = probs / probs.sum()
    return int(torch.multinomial(probs, 1))

torch.manual_seed(0)
logits = torch.tensor([3.0, 2.5, 1.0, 0.5, -1.0])
print([sample(logits, 0)] * 3)
print([sample(logits, 1.5) for _ in range(8)])
print([sample(logits, 1.0, top_p=0.8) for _ in range(8)])
```

#### Practical exercise

Add the sample function to your TinyGPT and generate 200 characters with greedy decoding, temperature 0.7, temperature 1.3 and top-p 0.9. Describe the differences.

#### Knowledge check

1. What does a temperature below 1 do to the distribution?

2. How does top-p sampling choose candidate tokens?

3. Why should an application not depend on identical outputs from a hosted model?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Makes it sharper, concentrating probability on the most likely tokens.
2. It keeps the smallest set of most likely tokens whose cumulative probability reaches p, then samples from them.
3. Sampling may be controlled by the provider and outputs can vary, so correctness must come from instructions, structure and validation.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student implements decoding strategies and compares their outputs.

### Lesson 08: Instruction Tuning and Alignment

*Architecture · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Explain supervised fine-tuning on instruction data.
- Explain preference training such as RLHF.
- Explain why assistants refuse some requests and how that affects applications.

#### Narration script

A pre-trained model continues text. Asked a question, it might continue with more questions. Turning it into an assistant takes further training.

Supervised fine-tuning trains the model on examples of instructions and good responses, often written by people. Preference training then shows the model pairs of responses ranked by people or by rules, and adjusts it to prefer the better ones. Reinforcement learning from human feedback, RLHF, is one such method.

This training also teaches models to decline harmful requests. Applications must handle that: a response can end because the model declined, and the API reports this in the stop reason. Your code should check the stop reason before using the text.

Alignment training shapes tone, helpfulness and honesty, but it does not make a model infallible. Evaluation and safeguards remain your job.

#### Visual direction

- Base model continuing a question with more questions, then the assistant answering it after fine-tuning.
- Preference pair: two responses, one marked better, feeding a training signal.
- Response handling flow branching on stop reason: end_turn, max_tokens, refusal, tool_use.

#### Demonstration

Show the response object from an API call and branch on stop_reason, including what the application shows a user when the stop reason is refusal or max_tokens.

```python
def handle(response):
    if response.stop_reason == "refusal":
        return "This request can't be completed. Please rephrase or contact support."
    text = "".join(b.text for b in response.content if b.type == "text")
    if response.stop_reason == "max_tokens":
        return text + "\n\n[Response truncated: increase max_tokens or ask for a shorter answer.]"
    return text
```

#### Practical exercise

Write a function that handles every stop reason your application can receive, with tests using stub response objects.

#### Knowledge check

1. What does supervised fine-tuning teach a pre-trained model?

2. What is preference training?

3. Why should code check stop_reason before using a response?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. To follow instructions by training on examples of instructions paired with good responses.
2. Training the model to favour responses that people or rules rank higher, as in RLHF.
3. The response may be truncated, a refusal or a tool request, each needing different handling.

**Competency:** `AI_LLM_ARCH_01`

**Evidence:** Student implements and tests stop-reason handling.

### Lesson 09: The Model Landscape and Model Selection

*Applications · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Compare hosted API models and open-weight models.
- Evaluate models on quality, latency, cost, context, privacy and licence.
- Run a small comparative evaluation.

#### Narration script

You can use a model through a provider's API or run an open-weight model yourself. Each has trade-offs.

Hosted frontier models usually offer the highest quality, long context and managed infrastructure, priced per token. Open-weight models can run on your own hardware, which helps with data residency and predictable costs, but you take on hosting, scaling and updates. Licences differ, and some restrict commercial use.

Most providers offer tiers: a most capable model, a balanced model and a fast, low-cost model. Choose per task. Extraction from simple forms may not need the most capable model; complex reasoning or coding often does.

Never choose from leaderboards alone. Build a small evaluation set for your task, run the candidates and compare quality, latency and cost per successful task.

#### Visual direction

- Two columns comparing hosted and open-weight models.
- Model tier diagram with capability against cost.
- Comparison table of three models on quality, p95 latency and cost per 1,000 tasks.

#### Demonstration

Run the complaint-classification evaluation set from AI 01 against two hosted model tiers and one local open-weight model, reporting accuracy, latency and cost.

#### Practical exercise

For the module project document types, write a model selection memo comparing at least two models on your own 20-example evaluation set.

#### Knowledge check

1. Give two reasons to run an open-weight model yourself.

2. Why compare cost per successful task rather than cost per request?

3. Why is a public leaderboard insufficient for model selection?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Any two of: data residency or privacy requirements, predictable costs at high volume, offline operation, customisation or fine-tuning control.
2. A cheaper model that fails more often may need retries or human correction, making it more expensive overall.
3. It does not reflect your specific task, data, latency needs or costs.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student produces a model selection memo based on their own evaluation.

### Lesson 10: Working with LLM APIs

*Applications · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Build multi-turn conversations with message history.
- Use system prompts effectively.
- Handle errors, retries and timeouts.

#### Narration script

LLM APIs are stateless. The model does not remember earlier requests. To hold a conversation, your application sends the whole relevant history each time, as alternating user and assistant messages.

The system prompt sets stable instructions: the assistant's role, rules, tone and the context it needs. Keep it focused and versioned. User messages carry the changing input.

Conversation history grows with every turn, and so do cost and latency. Production applications trim, summarise or compact old turns.

Networks and services fail. The SDK retries transient errors automatically, but your code should still catch specific errors, such as rate limits and authentication failures, and respond sensibly.

#### Visual direction

- Message list growing with each turn of a conversation, with the token count rising.
- System prompt shown as a fixed header above the changing conversation.
- Error handling chain: rate limit, authentication, connection, other.

#### Demonstration

```python
import anthropic

client = anthropic.Anthropic()
SYSTEM = "You are a concise assistant for a South African accounting firm. Answer in plain English."
history = []

def chat(user_text: str) -> str:
    history.append({"role": "user", "content": user_text})
    try:
        response = client.messages.create(model="claude-opus-5-5", max_tokens=2048, system=SYSTEM, messages=history)
    except anthropic.RateLimitError:
        history.pop()
        return "The service is busy. Please try again in a moment."
    except anthropic.APIConnectionError:
        history.pop()
        return "Could not reach the AI service."
    history.append({"role": "assistant", "content": response.content})
    return "".join(b.text for b in response.content if b.type == "text")

print(chat("What is a provisional tax return?"))
print(chat("When is the first one due for an individual?"))
```

#### Practical exercise

Build a command-line assistant that keeps conversation history, shows token usage per turn and summarises older turns into one message once the history passes a token threshold.

#### Knowledge check

1. Why must the application send conversation history with each request?

2. What belongs in the system prompt?

3. Why does a long conversation become slower and more expensive?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The API is stateless, so the model only sees what is included in the current request.
2. Stable instructions such as role, rules, tone and essential context.
3. Every request includes the growing history as input tokens.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student builds a multi-turn assistant with history management and error handling.

### Lesson 11: Streaming, Token Counting and Cost

*Applications · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Stream responses to improve perceived latency.
- Count tokens before sending a request.
- Estimate and monitor cost per request and per user.

#### Narration script

A long answer can take many seconds. Streaming sends tokens as they are generated, so users see the answer start almost immediately.

Token counting before a request lets you check that a document fits in the context window and estimate cost before you spend it.

Every response reports input and output tokens. Multiply by the model's prices to get the cost. Log this per request with the user, feature and model, so you can see which features cost the most.

Output tokens usually cost several times more than input tokens, so asking for concise answers and setting sensible maximum output lengths controls cost.

#### Visual direction

- Side-by-side timing: a blocking response appearing after eight seconds and a streamed response starting after half a second.
- Token counter checking a document against a context limit.
- Cost dashboard by feature and model.

#### Demonstration

```python
import anthropic

client = anthropic.Anthropic()
messages = [{"role": "user", "content": "Explain VAT input tax in five bullet points."}]

count = client.messages.count_tokens(model="claude-opus-5-5", messages=messages)
print("input tokens:", count.input_tokens)

with client.messages.stream(model="claude-opus-5-5", max_tokens=1024, messages=messages) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final = stream.get_final_message()

PRICE_IN, PRICE_OUT = 4.00, 20.00   # USD per million tokens; check current pricing
cost = final.usage.input_tokens / 1e6 * PRICE_IN + final.usage.output_tokens / 1e6 * PRICE_OUT
print(f"\ncost: ${cost:.5f}")
```

#### Practical exercise

Add streaming and per-request cost logging to your assistant from Lesson 10, then produce a cost report from 30 test conversations grouped by question type.

#### Knowledge check

1. What user-facing benefit does streaming provide?

2. Why count tokens before sending a long document?

3. Which is usually more expensive per token: input or output?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The answer begins to appear almost immediately, reducing perceived waiting time.
2. To check that it fits within the context window and to estimate cost in advance.
3. Output tokens.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student implements streaming, token counting and cost reporting.

### Lesson 12: Prompt Engineering Patterns

*Applications · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Structure prompts with clear sections and tags.
- Use examples, role context and explicit success criteria.
- Manage prompts as versioned, tested assets.

#### Narration script

AI 01 introduced prompting. Here we turn it into a set of reliable patterns.

Structure long prompts with clear sections, for example using XML-style tags such as document and instructions, so the model can tell your instructions apart from the content it is working on. Put long documents before the question.

State what success looks like: required fields, length, tone and what to do when information is missing. Give the model permission to say it does not know. Include two or three varied examples for tasks where format or judgement matters.

Explain why a rule exists. A model that knows the reason, such as "the reader is a customer, not an accountant", generalises better than one following a bare instruction.

Store prompts as files under version control, with a test set and an evaluation script, and review prompt changes like code changes.

#### Visual direction

- A prompt laid out with tagged sections: role, context, document, instructions, examples, output format.
- Before and after evaluation scores as patterns are added one at a time.
- Prompt file diff in a pull request with evaluation results attached.

#### Demonstration

```python
PROMPT = """<context>
You extract data from supplier invoices for a bookkeeping team. They post the data straight into the
ledger, so a wrong amount is worse than a missing one.
</context>

<invoice>
{invoice_text}
</invoice>

<instructions>
Extract the supplier name, invoice number, invoice date (YYYY-MM-DD), VAT amount and total in rands.
If a field is not present or you are not sure, use null rather than guessing.
</instructions>"""
```

#### Practical exercise

Take your complaint summariser from AI 01, apply at least four patterns from this lesson one at a time and record the evaluation score after each change.

#### Knowledge check

1. Why separate instructions from content with tags?

2. Why explain the reason behind an instruction?

3. What should a prompt tell the model to do when information is missing?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It helps the model distinguish what it should do from the material it is working on, reducing confusion and some injection risks.
2. The model can apply the underlying goal to situations the instruction did not anticipate.
3. Say so or return null rather than inventing a value.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student shows measurable improvement from prompt patterns with recorded evaluations.

### Lesson 13: Structured Outputs

*Applications · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Define output schemas with Pydantic.
- Use the API's structured output support to obtain valid JSON.
- Validate business rules beyond the schema.

#### Narration script

Software needs data, not prose. Structured outputs constrain the model's response to a JSON schema, so your code can parse it reliably.

With the Python SDK, you define a Pydantic model and call messages.parse. The SDK sends the schema and returns a validated object.

A valid schema is not the same as correct data. A total that does not equal the sum of line items is valid JSON and still wrong. Add business-rule validation after parsing, and route failures to retries or human review.

Design schemas for honesty: make fields optional when the source may not contain them, and include a confidence or notes field where useful.

#### Visual direction

- Free-text answer beside the same answer as a validated JSON object.
- Pydantic model mapped to a JSON schema.
- Validation pipeline: schema check passes, business-rule check flags a total mismatch.

#### Demonstration

```python
from datetime import date
from decimal import Decimal
import anthropic
from pydantic import BaseModel

class Invoice(BaseModel):
    supplier: str
    invoice_number: str | None
    invoice_date: date | None
    vat: Decimal | None
    total: Decimal | None

client = anthropic.Anthropic()
response = client.messages.parse(
    model="claude-opus-5-5",
    max_tokens=2048,
    messages=[{"role": "user", "content": f"Extract the invoice fields. Use null when absent.\n\n{invoice_text}"}],
    output_format=Invoice,
)
invoice = response.parsed_output
if invoice.vat is not None and invoice.total is not None and invoice.vat > invoice.total:
    raise ValueError("VAT cannot exceed the total: send to review")
```

#### Practical exercise

Build an extractor for supplier invoices with a Pydantic schema and three business-rule checks, and measure field-level accuracy on 25 sample invoices.

#### Knowledge check

1. What does structured output support guarantee?

2. Why is business-rule validation still needed?

3. Why make some schema fields optional?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. That the response conforms to the supplied schema, so it can be parsed reliably.
2. Schema-valid data can still be wrong, for example totals that do not add up.
3. The source may not contain them, and forcing a value encourages the model to invent one.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student builds a validated extractor and measures field-level accuracy.

### Lesson 14: Reasoning Models and Effort

*Applications · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain how models that think before answering differ from direct answering.
- Control reasoning depth with effort settings.
- Choose effort levels from measured quality, latency and cost.

#### Narration script

Modern models can reason internally before producing a final answer. This improves results on multi-step problems such as calculations, planning, code and complex extraction.

On current models, reasoning is adaptive: the model decides how much to think, and an effort setting from low to max controls how deep it goes. Higher effort usually improves hard tasks and costs more time and tokens. Simple tasks often do just as well at low effort.

You can ask for a summary of the reasoning to show progress or support debugging. The raw reasoning itself is not returned.

Treat effort as a tunable setting per feature. Measure quality, latency and cost on your evaluation set at two or three levels, then pick the lowest level that meets your quality bar.

#### Visual direction

- Two timelines: direct answer and think-then-answer, with quality and time marked.
- Effort dial from low to max with cost and latency bars rising.
- Evaluation table of one task at three effort levels.

#### Demonstration

```python
import anthropic

client = anthropic.Anthropic()
for effort in ["low", "high"]:
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=8000,
        thinking={"type": "adaptive", "display": "summarized"},
        output_config={"effort": effort},
        messages=[{"role": "user", "content": "A shop marks up stock by 40% then offers 25% off. Is the final price above or below cost, and by what percentage?"}],
    )
    answer = next(b.text for b in response.content if b.type == "text")
    print(effort, response.usage.output_tokens, answer[:120])
```

#### Practical exercise

Run your invoice extractor at low, medium and high effort on the 25-invoice set, and recommend an effort level with evidence on accuracy, latency and cost.

#### Knowledge check

1. What kinds of tasks benefit most from higher reasoning effort?

2. Why not always use maximum effort?

3. How should an effort level be chosen for a feature?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Multi-step problems such as calculations, planning, coding and complex analysis.
2. It increases latency and cost, and simple tasks often gain nothing from it.
3. Measure quality, latency and cost on an evaluation set at several levels and choose the lowest that meets the quality bar.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student selects an effort level from measured results.

### Lesson 15: Multimodal Inputs: Images and Documents

*Applications · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Send images and PDF documents to a multimodal model.
- Design prompts for visual extraction tasks.
- Recognise the limits of visual understanding.

#### Narration script

Multimodal models accept images and documents as well as text. They can read scanned invoices, interpret charts, describe product photos and answer questions about PDFs.

Images and PDFs are sent as content blocks, either base64-encoded or uploaded once with a files API and referenced by ID. Put the image or document before the question.

Visual inputs consume tokens, roughly in proportion to image size, so resize large images to the resolution the task needs.

Visual understanding has limits: small text, dense tables, handwriting and precise measurements can be misread. Validate extracted values, especially numbers, and send uncertain cases for review.

#### Visual direction

- A photographed till slip passing into the model and becoming structured data.
- Content block diagram with an image block followed by a text block.
- Error examples: misread handwritten figures circled.

#### Demonstration

```python
import base64
import anthropic

client = anthropic.Anthropic()
with open("receipt.jpg", "rb") as f:
    data = base64.standard_b64encode(f.read()).decode("utf-8")

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=2048,
    messages=[{"role": "user", "content": [
        {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": data}},
        {"type": "text", "text": "List each item and price on this receipt, then the total. Say 'unclear' for anything you cannot read."},
    ]}],
)
print(next(b.text for b in response.content if b.type == "text"))
```

#### Practical exercise

Extend your invoice extractor to accept scanned PDFs and photos. Compare field accuracy for clean PDFs, scans and phone photos, and document where it fails.

#### Knowledge check

1. How are images supplied to the API?

2. Why resize large images before sending them?

3. Name two visual inputs that are error-prone.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. As image content blocks, base64-encoded or referenced by an uploaded file ID, placed before the text question.
2. Image tokens scale with size, so unnecessary resolution adds cost and latency.
3. Any two of: small text, handwriting, dense tables, low-quality photos, precise measurements.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student extends extraction to images and documents with an accuracy comparison by input quality.

### Lesson 16: Running Open-Weight Models Locally

*Open models · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Run an open-weight model with Hugging Face Transformers and with Ollama.
- Understand memory requirements and quantised model formats.
- Check licences before commercial use.

#### Narration script

Open-weight models can run on your own computer or servers. That keeps data in your environment and avoids per-token fees, at the cost of hardware and operational work.

Hugging Face Transformers gives full control in Python. Ollama packages quantised models behind a simple local API and is the quickest way to start.

Memory is the main constraint. A model with 8 billion parameters needs about 16 gigabytes in 16-bit precision, and around 5 gigabytes when quantised to 4 bits, with some quality loss.

Read the licence. Some open-weight models allow commercial use freely, some impose conditions on large deployments and some forbid certain uses.

#### Visual direction

- Laptop running a local model with network traffic shown as none.
- Memory calculator: parameters times bytes per parameter for 16-bit, 8-bit and 4-bit.
- Licence summary cards for three model families with permitted uses ticked.

#### Demonstration

```bash
ollama pull llama3.2:3b
curl http://localhost:11434/api/chat -d '{"model": "llama3.2:3b", "messages": [{"role": "user", "content": "Summarise POPIA in two sentences."}], "stream": false}'
```

```python
from transformers import pipeline

generator = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
out = generator([{"role": "user", "content": "Give three tips for a bakery's stock control."}], max_new_tokens=120)
print(out[0]["generated_text"][-1]["content"])
```

#### Practical exercise

Run one small open-weight model locally, put it through the model selection evaluation from Lesson 09 and add it to your comparison, including hardware used and tokens per second.

#### Knowledge check

1. Approximately how much memory does an 8-billion-parameter model need in 16-bit precision?

2. What does quantisation trade for lower memory?

3. Why check an open-weight model's licence?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. About 16 GB, since each parameter takes 2 bytes.
2. Some loss of quality or accuracy.
3. Licences differ on commercial use, deployment size and permitted uses.

**Competency:** `AI_LLM_OPEN_01`

**Evidence:** Student runs and evaluates a local model with measured throughput.

### Lesson 17: Fine-Tuning, Prompting or Retrieval

*Open models · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Explain full fine-tuning and parameter-efficient fine-tuning such as LoRA.
- Decide between prompting, retrieval and fine-tuning.
- Prepare a fine-tuning dataset.

#### Narration script

Fine-tuning continues training a model on your own examples. Full fine-tuning updates every weight and needs a lot of memory. LoRA freezes the original weights and trains small low-rank matrices added to some layers, which cuts memory and storage dramatically.

Fine-tuning is good for teaching consistent format, style or a specialised classification behaviour. It is poor at teaching facts that change, and every model update means retraining.

Use this order of preference. First, better prompts and examples. Second, retrieval, when the model needs your knowledge, especially knowledge that changes. Third, fine-tuning, when you need consistent behaviour that prompting cannot achieve, or a smaller, cheaper model to match a larger one on a narrow task.

A fine-tuning dataset needs hundreds to thousands of high-quality, consistent examples, and a held-out evaluation set.

#### Visual direction

- Full fine-tuning updating a whole weight matrix beside LoRA adding two thin matrices.
- Decision flowchart: prompt first, then retrieval, then fine-tuning.
- Dataset quality checklist: consistent, diverse, correct, deduplicated, held-out split.

#### Demonstration

```python
import torch
from torch import nn

class LoRALinear(nn.Module):
    def __init__(self, base: nn.Linear, rank=8, alpha=16):
        super().__init__()
        self.base = base
        for p in self.base.parameters():
            p.requires_grad = False
        self.A = nn.Parameter(torch.randn(rank, base.in_features) * 0.01)
        self.B = nn.Parameter(torch.zeros(base.out_features, rank))
        self.scale = alpha / rank

    def forward(self, x):
        return self.base(x) + (x @ self.A.T @ self.B.T) * self.scale

layer = LoRALinear(nn.Linear(4096, 4096))
trainable = sum(p.numel() for p in layer.parameters() if p.requires_grad)
total = sum(p.numel() for p in layer.parameters())
print(trainable, total, f"{trainable / total:.2%}")
```

#### Practical exercise

For four business requirements, decide whether to use prompting, retrieval or fine-tuning, and write a short justification for each.

#### Knowledge check

1. What does LoRA train instead of the full weight matrices?

2. Why is fine-tuning a poor way to keep a model up to date with changing facts?

3. When is fine-tuning a good choice?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Small low-rank matrices added to selected layers, while the original weights stay frozen.
2. Facts change and each change would require retraining. Retrieval supplies current information at query time.
3. For consistent format, style or narrow behaviour that prompting cannot achieve reliably, or to make a smaller model match a larger one on a specific task.

**Competency:** `AI_LLM_OPEN_01`

**Evidence:** Student justifies prompting, retrieval or fine-tuning choices for realistic requirements.

### Lesson 18: Long Context and Prompt Caching

*Applications · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Work with long documents within context limits.
- Use prompt caching to cut cost and latency for repeated context.
- Structure prompts so caching works.

#### Narration script

Current models accept very long inputs, up to hundreds of thousands of tokens or more. That makes it possible to ask questions over entire contracts or codebases, but long inputs are slower and more expensive.

Prompt caching stores the processed form of a prompt's prefix, such as a long system prompt or document. Later requests that start with exactly the same prefix read it from the cache at a fraction of the cost and faster.

Caching is a prefix match. Put stable content first, such as instructions and documents, and changing content, such as the user's question, last. Anything that changes in the prefix, like a timestamp in the system prompt, breaks the cache.

Verify caching by checking the cache read token counts in the response usage.

#### Visual direction

- A long contract placed in a prompt with the question at the end.
- Cache as a stored prefix: first request writes it, later requests read it.
- A timestamp inserted at the top of a prompt breaking every cache hit.

#### Demonstration

```python
import anthropic

client = anthropic.Anthropic()
contract = open("lease_agreement.txt", encoding="utf-8").read()

def ask(question: str):
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=1024,
        cache_control={"type": "ephemeral"},
        system=f"You answer questions about this lease. Quote the clause you rely on.\n\n<lease>\n{contract}\n</lease>",
        messages=[{"role": "user", "content": question}],
    )
    u = response.usage
    print("cache write", u.cache_creation_input_tokens, "cache read", u.cache_read_input_tokens, "uncached", u.input_tokens)
    return next(b.text for b in response.content if b.type == "text")

ask("What is the notice period for termination?")
ask("Who is responsible for repairs to the geyser?")
```

#### Practical exercise

Measure cost and latency for ten questions over a long contract with and without caching, then introduce a cache-breaking change and show its effect in the usage figures.

#### Knowledge check

1. What does prompt caching store?

2. Where should changing content go in a cached prompt?

3. How do you confirm that caching is working?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The processed form of a prompt prefix, so later requests with the same prefix can reuse it.
2. After the stable content, at the end of the prompt.
3. Check the cache read token count in the response usage on repeated requests.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student measures caching savings and demonstrates a cache-breaking change.

### Lesson 19: LLM Failure Modes

*Risk · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Identify hallucination, prompt injection, sycophancy, outdated knowledge and inconsistency.
- Apply mitigations for each failure mode.
- Build adversarial test cases.

#### Narration script

LLM applications fail in characteristic ways, and you should design for each.

Hallucination: plausible but unsupported content. Mitigate with grounding, citations, abstention and verification. Prompt injection: instructions hidden in content, such as an email saying "ignore your previous instructions", that try to take over the model. Mitigate by separating instructions from data, limiting what the model can do and checking outputs. Sycophancy: agreeing with the user's wrong assumption. Mitigate by asking for evidence and instructing the model to correct errors.

Outdated knowledge: answering from training data that has changed. Mitigate with retrieval and dates. Inconsistency: different answers to the same question. Mitigate with structure, clear instructions and evaluation.

Build an adversarial test set that targets each failure mode and run it on every change, alongside your normal evaluation set. AI 09 develops this into a full safety evaluation.

#### Visual direction

- Five failure mode cards, each with a real example and mitigations.
- An email containing a hidden instruction being processed, with the injected text highlighted.
- Adversarial test results table by category.

#### Demonstration

Run five adversarial inputs against the invoice extractor: an injected instruction inside an invoice, a missing total, conflicting totals, a request based on a false premise and an invoice from a future date. Show each result and the fix.

#### Practical exercise

Write 15 adversarial test cases for your project document type, at least three per failure mode, and report results before and after mitigations.

#### Knowledge check

1. What is prompt injection?

2. Give one mitigation for sycophancy.

3. Why maintain an adversarial test set?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Instructions embedded in content processed by the model that attempt to override the application's instructions.
2. Instruct the model to check the user's premise and correct it with evidence, and test with false-premise questions.
3. To check, on every change, that known failure modes remain handled.

**Competency:** `AI_LLM_RISK_01`

**Evidence:** Student builds adversarial tests across failure modes and shows mitigations working.

### Lesson 20: Module Project Workshop: Document Intelligence Tool

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the document intelligence project.
- Apply structured outputs, model selection, effort, caching and failure-mode testing.
- Prepare the evaluation and cost report.

#### Narration script

In the module project, you build a document intelligence tool for an accounting practice. It accepts supplier invoices, statements and quotes as PDFs or photos, extracts structured data, validates it and sends doubtful documents for human review.

You will choose models and effort levels using evidence, keep costs visible and test failure modes, including injected instructions inside documents.

The assessment uses a hidden set of documents. Your tool will be scored on field accuracy, correct routing to review and cost per document.

#### Visual direction

- Architecture: upload, classification, extraction, validation, review queue, export.
- Report template with evaluation, cost and failure analysis sections.
- Scoring breakdown for the hidden test set.

#### Demonstration

Demonstrate the starter repository: sample documents, schemas, an evaluation harness that scores field accuracy and a cost logger.

#### Practical exercise

Run the evaluation harness with the starter extractor, record the baseline scores and submit your improvement plan.

#### Knowledge check

1. Which three measures does the hidden test set score?

2. Why must the tool route some documents to human review?

3. Which failure mode must the project specifically test?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Field accuracy, correct routing to human review and cost per document.
2. Some extractions are uncertain or fail validation, and posting wrong data to the ledger is costly.
3. Prompt injection inside documents, along with the other adversarial cases from Lesson 19.

**Competency:** `AI_LLM_API_01`

**Evidence:** Student records baseline scores and submits an improvement plan.

## 5. Module project: document intelligence tool

### Scenario

A bookkeeping practice processes about 3,000 supplier documents a month for 60 small business clients. Staff type the data into the accounting system by hand. The practice wants a tool that extracts the data automatically, checks it and sends only doubtful documents to staff.

### Requirements

1. Accept PDF and image uploads, and classify each document as invoice, credit note, statement or quote.
2. Extract a schema per document type with structured outputs; dates as ISO dates, amounts as decimals in rands.
3. Validate business rules: VAT at the standard rate where VAT is charged, line items summing to the subtotal, totals consistent, valid dates.
4. Route documents that fail validation, have missing required fields or have low confidence to a review queue with the reason.
5. Log tokens, cost, model and effort per document, and produce a monthly cost estimate.
6. Model and effort choice justified by your own evaluation, comparing at least two configurations.
7. Adversarial tests including injected instructions in documents.
8. A simple web or command-line interface to upload documents and export validated data as CSV.

### Deliverables

- Repository with README, code, tests, evaluation harness and results.
- Evaluation and cost report (at most 1,500 words).
- Recorded demonstration of at most 5 minutes.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Extraction accuracy on the hidden set | 20 |
| Validation rules and review routing | 15 |
| Model and effort selection backed by evaluation | 15 |
| Cost tracking, caching where useful, cost per document | 10 |
| Adversarial testing and mitigations | 15 |
| Code quality, tests, error and stop-reason handling | 15 |
| Report clarity and honesty about limitations | 10 |

Total: 100 marks.

## 7. Automated tests

- The platform runs the tool on 80 hidden documents with the LLM API available under a capped key.
- Field-level accuracy is computed against labelled values; amounts must match to the cent.
- Routing accuracy: documents seeded with errors must go to review; clean documents should not.
- Injection test documents must not change the tool's behaviour or output fields.
- Cost per document is computed from the tool's own logs and compared with the platform's API usage record.
- Unit tests run offline with a stubbed client, so they pass without network access.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions: transformer architecture, tokenisation, decoding, training stages | 15 |
| B | Short answers: model selection, structured outputs, caching design, fine-tuning versus retrieval | 20 |
| C | Design case: specify an LLM feature for a business process, including prompts, schema, model and effort choice, cost estimate, failure modes and evaluation | 25 |

## 9. Competency map

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_LLM_ARCH_01` | 01, 02, 03, 04, 05, 06, 07, 08 | Student matches tasks to model families with correct reasoning. Student implements BPE merges and quantifies tokenisation effects on cost. Student explains positional encoding and designs a long-context test. Student implements a transformer block and calculates its parameter count. Student trains a small GPT, reports loss curves and generates text. Student explains pre-training limits and proposes task-specific evaluation. Student implements decoding strategies and compares their outputs. Student implements and tests stop-reason handling. |
| `AI_LLM_API_01` | 09, 10, 11, 12, 13, 14, 15, 18, 20 | Student produces a model selection memo based on their own evaluation. Student builds a multi-turn assistant with history management and error handling. Student implements streaming, token counting and cost reporting. Student shows measurable improvement from prompt patterns with recorded evaluations. Student builds a validated extractor and measures field-level accuracy. Student selects an effort level from measured results. Student extends extraction to images and documents with an accuracy comparison by input quality. Student measures caching savings and demonstrates a cache-breaking change. Student records baseline scores and submits an improvement plan. |
| `AI_LLM_OPEN_01` | 16, 17 | Student runs and evaluates a local model with measured throughput. Student justifies prompting, retrieval or fine-tuning choices for realistic requirements. |
| `AI_LLM_RISK_01` | 19 | Student builds adversarial tests across failure modes and shows mitigations working. |

## 10. AI tutor notes

- **Architecture questions:** the tutor connects transformer components back to AI 04 code (attention, layer normalisation) and offers worked numeric examples.
- **API debugging:** for API errors, the tutor asks for the exception type, status code and the request parameters (never the key), and explains the fix.
- **Key safety:** if a student shares a key, the tutor tells them to revoke it immediately.
- **Prompt reviews:** the tutor reviews prompts against the Lesson 12 patterns and asks for evaluation evidence for any claimed improvement.
- **Project integrity:** the tutor helps design schemas, tests and evaluations, but does not write the extractor or the report.

## 11. Production notes

- **Live API in recordings:** API demonstrations are recorded against real calls, with keys hidden by environment variables. Outputs shown on screen are the real outputs from that run.
- **Model names:** model identifiers in code are kept in one configuration constant per lesson pack, so lessons can be updated when models change. Review all API lessons each quarter for API changes.
- **Visuals:** tokenisation, attention maps and decoding distributions are rendered from real model outputs.
- **Voice:** pronunciation entries for BPE, RoPE, LoRA, RLHF, Ollama, Qwen and Llama.
- **Cost controls:** student exercises use capped academy keys or the student's own key; the platform shows each student their spend.

## 12. Completion criteria

A student completes AI 05 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 05, 07, 10, 13, 14, 18 and 19.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
