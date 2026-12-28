// The order of the course. Every lesson may only use ideas from lessons above it.
import { existsSync } from 'node:fs';
export const site = { title: 'Around the Model', sub: 'AI systems, agents, harnesses and sovereign AI from first principles', prefix: 'atm' };
export const parts = [
  { id: 'start', dir: '0-start', title: 'Before you start', blurb: '', lessons: ['why', 'how-to-use', 'setup', 'answers', 'roadmap'] },
  { id: 'systems', dir: '1-systems', n: 1, title: 'AI system design', blurb: 'What happens between a question and its answer, what it costs, and how to build a product around it that stays fast, right and standing.',
    groups: [['One request, step by step', ['tokens', 'next-token', 'attention', 'context-window', 'prefill-decode']],
      ['Time, money and form', ['latency', 'price', 'sampling', 'structured-output']],
      ['The shape of a product', ['reference-design', 'streaming', 'caching', 'model-routing']],
      ['Give it knowledge', ['embeddings', 'vector-search', 'chunking', 'hybrid-search', 'rag', 'memory-kinds', 'tune-or-retrieve']],
      ['Know whether it works', ['evals', 'judges', 'eval-statistics', 'observability']],
      ['Keep it standing', ['failures', 'queues', 'capacity', 'tenants']],
      ['Complete designs', ['design-method', 'case-support', 'case-documents', 'case-voice']]] },
  { id: 'serving', dir: '2-serving', n: 2, title: 'Run and deploy a model', blurb: 'What a model server really does, how to choose a model and size the machine by hand, when to run your own, and the whole way from a laptop to production.',
    groups: [['Inside the model server', ['weights-memory', 'kv-cache', 'speed-limit', 'quantisation', 'batching', 'paged-cache', 'speculative', 'experts', 'many-gpus', 'split-serving']],
      ['Choose', ['choose-model', 'licences', 'benchmarks', 'hardware', 'sizing', 'api-or-own']],
      ['Your first servers', ['run-local', 'model-server', 'load-test', 'kubernetes', 'autoscaling']],
      ['The whole deployment flow', ['flow-map', 'versions', 'gate', 'rollout', 'monitoring', 'rollback']]] },
  { id: 'agents', dir: '3-agents', n: 3, title: 'Agent system design', blurb: 'When an agent is needed and when it is not, the loop at its heart, every main design pattern with its price, and how to run agents at scale.',
    groups: [['What an agent is', ['agent-or-not', 'agent-loop', 'tools', 'agent-state', 'stopping']],
      ['The design patterns', ['pattern-map', 'chaining', 'routing', 'parallel', 'orchestrator', 'evaluator-loop', 'plan-execute', 'handoff', 'blackboard', 'human-loop', 'event-agents']],
      ['Many agents', ['one-or-many', 'shared-work', 'mcp', 'a2a']],
      ['Run them at scale', ['durable', 'agent-workers', 'agent-cost', 'agent-evals', 'agent-deploy']],
      ['Complete designs', ['case-research', 'case-coding', 'case-ops']]] },
  { id: 'harness', dir: '4-harness', n: 4, title: 'Harness engineering', blurb: 'A model on its own can only write text. The harness makes it useful, safe and affordable. How to build everything around the model, piece by piece, and prove that each piece helps.',
    groups: [['The idea', ['what-harness', 'guides-sensors']],
      ['Context', ['context-budget', 'context-order', 'compaction', 'notes', 'skills']],
      ['Tools', ['tool-design', 'tool-results', 'editing', 'code-as-tool']],
      ['Control', ['permissions', 'verification', 'recovery', 'long-runs', 'subagents']],
      ['Improve it', ['transcripts', 'harness-evals', 'prune', 'build-harness']]] },
  { id: 'sandbox', dir: '5-sandbox', n: 5, title: 'Risks and sandboxes', blurb: 'What goes wrong when software acts by itself, and how to build the box that limits the damage, starting from the operating system.',
    groups: [['What can go wrong', ['agent-risks', 'incidents', 'injection', 'blast-radius']],
      ['A sandbox from the ground up', ['what-sandbox', 'kernel-line', 'namespaces', 'resource-limits', 'syscall-filter', 'landlock', 'own-container']],
      ['Stronger walls, controlled doors', ['isolation-ladder', 'egress', 'secret-proxy', 'sandbox-products']],
      ['Beyond the box', ['not-solved', 'approvals', 'agent-identity', 'stop-button', 'test-sandbox', 'project-box']]] },
  { id: 'sovereign', dir: '6-sovereign', n: 6, title: 'Sovereign AI', blurb: 'Who can switch it off, read it, or change its terms? What sovereignty means layer by layer, which model to choose, when and how to deploy it, and what it costs.',
    groups: [['What it means', ['what-sovereign', 'layers', 'degrees', 'residency-law', 'who-needs']],
      ['India and the world', ['india-build', 'india-rules', 'eu-rules', 'world-models']],
      ['Choose and deploy', ['which-model', 'languages', 'sov-designs', 'sov-offers', 'sov-cost', 'when-deploy']],
      ['Run it for years', ['hidden-dependencies', 'governance', 'exit-plan', 'case-bank']]] },
  { id: 'future', dir: '7-2027', n: 7, title: 'What will matter in 2027', blurb: 'The topics to learn next, each with what is true today, what is only forecast, and what to do about it now.',
    groups: [['Read the future with care', ['forecasts', 'longer-tasks', 'adoption']],
      ['What changes for builders', ['agent-payments', 'computer-use', 'learning-agents', 'small-models', 'train-agents', 'hardware-2027', 'rules-2027', 'trust']],
      ['On to physical AI', ['physical-ai', 'robot-agents']],
      ['Your plan', ['capstone', 'next-steps']]] },
];
for (const p of parts) if (p.groups) p.lessons = p.groups.flatMap(g => g[1]);
export const refs = [['patterns', 'Pattern finder'], ['numbers', 'Numbers sheet'], ['calculator', 'Calculators'], ['glossary', 'Glossary'], ['review', 'Review questions'], ['sources', 'Sources']];
const at = p => new URL('../content/' + p, import.meta.url).pathname;
export function lessonFiles() {
  const out = [];
  for (const p of parts) p.lessons.forEach((id, i) => { const path = at(`${p.dir}/${id}.md`); if (existsSync(path)) out.push({ id, path, part: p, n: i + 1 }); });
  for (const id of ['patterns', 'numbers', 'glossary']) if (existsSync(at(`reference/${id}.md`))) out.push({ id, path: at(`reference/${id}.md`), part: null });
  return out;
}
