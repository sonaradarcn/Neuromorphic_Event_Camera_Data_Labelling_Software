import { useCallback, useEffect, useState } from "react";
import { useI18n } from "../i18n/I18nContext";
import { getMcpOplog, type McpOp } from "../api/client";

// Recent MCP operations, shown when the status-bar MCP chip is clicked.
// Self-contained: fetches its own oplog on open and on refresh. Styled like the
// confirm / message modals (.confirmOverlay + .msgBox, Esc + backdrop close).
type Props = {
  visible: boolean;
  onClose: () => void;
};

// Local HH:MM:SS from an epoch-seconds timestamp.
function fmtTime(ts: number): string {
  const d = new Date(ts * 1000);
  const p = (n: number) => String(n).padStart(2, "0");
  return `${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
}

export function McpOpsDialog({ visible, onClose }: Props) {
  const { t } = useI18n();
  const [ops, setOps] = useState<McpOp[]>([]);
  const [loading, setLoading] = useState(false);

  const refresh = useCallback(() => {
    setLoading(true);
    getMcpOplog(50)
      .then((rows) => setOps(rows))
      .catch(() => setOps([]))
      .finally(() => setLoading(false));
  }, []);

  // Fetch on open.
  useEffect(() => {
    if (!visible) return;
    refresh();
  }, [visible, refresh]);

  // Esc closes.
  useEffect(() => {
    if (!visible) return;
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") onClose(); };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [visible, onClose]);

  if (!visible) return null;

  return (
    <div className="confirmOverlay" onMouseDown={onClose}>
      <div className="msgBox" onMouseDown={(e) => e.stopPropagation()}>
        <div className="msgBoxHeader">
          <span className="msgBoxIcon" style={{ background: "var(--accent)" }}>⚙</span>
          <span className="msgBoxTitle">{t("mcp.ops.title")}</span>
        </div>
        <div className="mcpOpsBody">
          {ops.length === 0 ? (
            <div className="mcpOpsEmpty">{t("mcp.ops.empty")}</div>
          ) : (
            <div className="mcpOpsList">
              {ops.map((op, i) => (
                <div className="mcpOpsRow" key={`${op.ts}-${i}`}>
                  <span className="mcpOpsTime">{fmtTime(op.ts)}</span>
                  <span className="mcpOpsDetail">{op.detail}</span>
                  {op.dataset_id && <span className="mcpOpsDataset">{op.dataset_id}</span>}
                </div>
              ))}
            </div>
          )}
        </div>
        <div className="msgBoxActions">
          <button className="msgBoxSecondary" onClick={refresh} disabled={loading}>{t("mcp.ops.refresh")}</button>
          <button className="msgBoxOk" onClick={onClose}>{t("confirm.ok")}</button>
        </div>
      </div>
    </div>
  );
}
