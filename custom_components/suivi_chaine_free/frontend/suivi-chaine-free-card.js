const echapper = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const urlSure = (v) => { try { const u = new URL(v, location.origin); return ["http:","https:"].includes(u.protocol) ? echapper(u.href) : ""; } catch { return ""; } };
class SuiviChaineFreeCard extends HTMLElement {
  setConfig(config) { this.config = config || {}; this.style.display = "block"; this.style.width = "100%"; }
  set hass(hass) {
    this._hass = hass;
    const id = this.config.entity || "sensor.suivi_chaine_free";
    const s = hass.states[id];
    if (!s) { this.innerHTML = `<ha-card style="padding:16px">Entité ${echapper(id)} introuvable</ha-card>`; return; }
    const a = s.attributes || {};
    const signature = JSON.stringify([s.state, a.channel, a.programme, a.jaquette, a.logo, this.config.largeur_ecran, this.config.taille_logo]);
    if (signature === this._signature) return;
    this._signature = signature; const w = Math.max(160, Math.min(560, Number(this.config.largeur_ecran) || 280)); const h = Math.round(w * 170 / 280); const badgeSize = Math.max(16, Math.min(120, Number(this.config.taille_logo) || Math.round(w * 32 / 280)));
    const screen = a.jaquette
      ? `<img src="${urlSure(a.jaquette)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">`
      : (a.logo ? `<img src="${urlSure(a.logo)}" style="max-width:55%;max-height:70%;object-fit:contain">` : `<div style="font-size:42px">📺</div>`);
    const badge = a.jaquette && a.logo
      ? `<div style="position:absolute;right:8px;top:8px;height:${badgeSize}px;max-width:${Math.round(badgeSize*2.4)}px;background:transparent;padding:0;box-sizing:border-box;display:flex;align-items:center;justify-content:flex-end;filter:drop-shadow(0 0 3px rgba(255,255,255,.95)) drop-shadow(0 0 6px rgba(255,255,255,.65))"><img src="${urlSure(a.logo)}" style="height:100%;width:auto;max-width:100%;object-fit:contain;transform:scale(1.12);transform-origin:right center"></div>` : "";
    this.innerHTML = `<ha-card style="background:transparent;border:none;box-shadow:none;padding:8px;text-align:center;display:flex;flex-direction:column;align-items:center;width:100%;box-sizing:border-box">
      <div style="position:relative;width:min(${w}px,100%);aspect-ratio:280/170;margin:0 auto;background:#f5f7fa;border:10px solid #111;border-radius:18px;box-shadow:0 10px 28px rgba(0,0,0,.38);overflow:hidden;display:flex;align-items:center;justify-content:center;box-sizing:border-box">${screen}${badge}</div>
      <div style="font-size:18px;font-weight:700;margin-top:8px">${echapper(s.state)}${a.channel ? " · " + echapper(a.channel) : ""}</div>
      <div style="font-size:14px;opacity:.85">${echapper(a.programme || "")}</div></ha-card>`;
  }
  getCardSize() { return 4; }
  static getConfigElement() {
    const el = document.createElement("suivi-chaine-free-card-editor");
    return el;
  }
  static getStubConfig() { return {entity: "sensor.suivi_chaine_free", largeur_ecran: 280, taille_logo: 32}; }
}
customElements.define("suivi-chaine-free-card", SuiviChaineFreeCard);
window.customCards = window.customCards || [];
window.customCards.push({type:"suivi-chaine-free-card",name:"Suivi Chaine Free",description:"Jaquette du programme, logo et chaîne du Freebox Player"});

class SuiviChaineFreeCardEditor extends HTMLElement {
  setConfig(config) { this.config = config || {}; this.render(); }
  set hass(hass) { this._hass = hass; }
  render() {
    const w = this.config.largeur_ecran || 280;
    const logo = this.config.taille_logo || 32;
    this.innerHTML = `<div style="padding:12px">
      <label style="display:block;margin-bottom:6px">Largeur de l'écran TV : <b id="w">${w} px</b></label>
      <div style="display:flex;gap:8px;align-items:center"><input id="largeur" type="range" min="180" max="520" step="10" value="${w}" style="flex:1"><input id="largeur-nombre" type="number" min="180" max="520" step="1" value="${w}" style="width:76px"></div>
      <label style="display:block;margin:14px 0 6px">Taille du logo : <b id="l">${logo} px</b></label>
      <div style="display:flex;gap:8px;align-items:center"><input id="logo" type="range" min="16" max="120" step="2" value="${logo}" style="flex:1"><input id="logo-nombre" type="number" min="16" max="120" step="1" value="${logo}" style="width:76px"></div>
    </div>`;
    const update = (key, value, label) => {
      const config = {...this.config, [key]: Number(value)};
      this.config = config;
      this.querySelector(label).textContent = value + " px";
      this.dispatchEvent(new CustomEvent("config-changed", {detail: {config}, bubbles: true, composed: true}));
    };
    const sync = (range, number, key, label) => {
      this.querySelector(range).addEventListener("input", (ev) => { this.querySelector(number).value = ev.target.value; update(key, ev.target.value, label); });
      this.querySelector(number).addEventListener("change", (ev) => { this.querySelector(range).value = ev.target.value; update(key, ev.target.value, label); });
    };
    sync("#largeur", "#largeur-nombre", "largeur_ecran", "#w");
    sync("#logo", "#logo-nombre", "taille_logo", "#l");
  }
}
customElements.define("suivi-chaine-free-card-editor", SuiviChaineFreeCardEditor);
