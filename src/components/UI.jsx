import React from 'react';
import { ArrowRight, CheckCircle2, Info, Plus, Trash2 } from 'lucide-react';
import { Link } from 'react-router-dom';

export function Card({ children, className = '' }) {
  return <section className={`card ${className}`}>{children}</section>;
}

export function Button({ children, variant = 'primary', ...props }) {
  return (
    <button className={`btn ${variant}`} {...props}>
      {children}
    </button>
  );
}

export function StatCard({ label, value, sub, accent = 'blue' }) {
  return (
    <Card className="stat">
      <span className="muted">{label}</span>
      <strong className={`accent-${accent}`}>{value}</strong>
      {sub && <small>{sub}</small>}
    </Card>
  );
}

export function Progress({ value, label }) {
  const safeValue = Math.max(0, Math.min(100, value));

  return (
    <div className="progress-wrap">
      {label && (
        <div className="progress-label">
          <span>{label}</span>
          <b>{Math.round(safeValue)}%</b>
        </div>
      )}
      <div className="progress">
        <i style={{ width: `${safeValue}%` }} />
      </div>
    </div>
  );
}

export function Empty({ title, body, action }) {
  return (
    <Card className="empty">
      <CheckCircle2 size={28} />
      <h3>{title}</h3>
      <p>{body}</p>
      {action}
    </Card>
  );
}

export function PageHeader({ eyebrow, title, body, action }) {
  return (
    <div className="page-header">
      <div>
        <span className="eyebrow">{eyebrow}</span>
        <h1>{title}</h1>
        <p>{body}</p>
      </div>
      {action}
    </div>
  );
}

export function Field({ label, ...props }) {
  return (
    <label className="field">
      <span>{label}</span>
      <input {...props} />
    </label>
  );
}

export function Select({ label, children, ...props }) {
  return (
    <label className="field">
      <span>{label}</span>
      <select {...props}>{children}</select>
    </label>
  );
}

export function Notice({ children }) {
  return (
    <div className="notice">
      <Info size={17} />
      <span>{children}</span>
    </div>
  );
}

export { Link, ArrowRight, Plus, Trash2 };
