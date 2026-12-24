/**
 * Variante A „Gemeinsamer Stab“ (eingesetzt): H und M teilen sich einen goldenen Stamm.
 * Variante B „Stab und Bahn“ liegt in public/logo/logo-b.svg.
 */
export function Zeichen({ groesse = 34 }: { groesse?: number }) {
  return (
    <svg width={(groesse * 52) / 32} height={groesse} viewBox="0 0 52 32" fill="none" aria-hidden="true" focusable="false">
      <path d="M4 4v24M4 16h18M22 4l13 17L48 4v24" stroke="currentColor" strokeWidth="2.5" strokeLinejoin="round" strokeLinecap="round" />
      <path d="M22 1.5v29" stroke="var(--gold)" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  );
}
