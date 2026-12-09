import Link from "next/link";

export function Brand() {
  return (
    <Link href="/" className="brand" aria-label="Software Engineering Academy home">
      <span className="brand-mark" aria-hidden="true">{"</>"}</span>
      <span>Software Engineering Academy</span>
    </Link>
  );
}

export function SiteHeader() {
  return (
    <header className="site-header">
      <div className="container">
        <Brand />
        <nav className="nav" aria-label="Main">
          <Link href="/programmes/software-engineering">Software Engineering</Link>
          <Link href="/programmes/ai-engineering">AI Engineering</Link>
          <Link href="/#how">How it works</Link>
          <Link href="/learn/m01/01">Free lesson</Link>
        </nav>
        <div className="nav-actions">
          <Link href="/dashboard" className="btn btn-ghost btn-small">Sign in</Link>
          <Link href="/programmes/software-engineering" className="btn btn-primary btn-small">Start learning</Link>
        </div>
      </div>
    </header>
  );
}

export function SiteFooter() {
  return (
    <footer className="site-footer">
      <div className="container">
        <span>Software Engineering Academy. Academy certificates are not accredited qualifications.</span>
        <span>Prototype build: content is generated from the curriculum repository.</span>
      </div>
    </footer>
  );
}
