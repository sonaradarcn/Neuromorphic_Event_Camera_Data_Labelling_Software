import { useState } from "react";
import { useI18n } from "../i18n/I18nContext";
import { useFps } from "../hooks/useFps";
import { McpOpsDialog } from "./McpOpsDialog";

type Props = {
  status: string;
  mcpStatus: { state: "idle" | "working"; detail: string };
  payloadCount: number;
  selectedCount: number;
  gpuName: string;
};

export function StatusBar({ status, mcpStatus, payloadCount, selectedCount, gpuName }: Props) {
  const { locale, t } = useI18n();
  const fps = useFps();
  const [opsOpen, setOpsOpen] = useState(false);
  // Colour hint: green = smooth, amber = sluggish, red = janky.
  const fpsColor = fps >= 50 ? "var(--success, #4caf50)" : fps >= 25 ? "var(--warning, #e0a000)" : "var(--danger, #e05050)";

  // MCP presence chip (bottom-left, always visible). Working shows a pulsing
  // amber dot + short detail; idle shows a steady green dot. Clicking it opens
  // the recent-ops log.
  const mcpText = mcpStatus.state === "working"
    ? `${t("mcp.status.working")}${mcpStatus.detail ? ` · ${mcpStatus.detail.slice(0, 40)}` : ""}`
    : t("mcp.status.idle");

  return (
    <div className="statusBar">
      <button
        type="button"
        className={`mcpChip ${mcpStatus.state === "working" ? "mcpChip--working" : "mcpChip--idle"}`}
        title={mcpStatus.detail || mcpText}
        onClick={() => setOpsOpen(true)}
      >
        <span className="mcpChip__dot" />
        <span className="mcpChip__label">{mcpText}</span>
      </button>
      <span className="statusRight">
        <span className="statusText" title={status}>{status}</span>
        <span style={{ color: fpsColor }} title="Render frames per second">{fps} FPS</span>
        <span>{payloadCount.toLocaleString()} pts</span>
        <span>Selected: {selectedCount.toLocaleString()}</span>
        <span>GPU: {gpuName}</span>
        <span>{locale}</span>
      </span>
      <McpOpsDialog visible={opsOpen} onClose={() => setOpsOpen(false)} />
    </div>
  );
}
