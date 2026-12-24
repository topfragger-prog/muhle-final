import { Glas } from './Glas';
import s from './Faq.module.css';

/** Natives <details>: funktioniert ohne JavaScript und mit Tastatur. */
export function Faq({ fragen, gruppe }: { fragen: { f: string; a: string }[]; gruppe: string }) {
  return (
    <Glas stufe="mittel" className={s.faq}>
      <div>{fragen.map((x) => <details key={x.f} name={gruppe}><summary>{x.f}<i aria-hidden="true" /></summary><p>{x.a}</p></details>)}</div>
    </Glas>
  );
}
