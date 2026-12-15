/* EPI BTP · script unique : menu, catalogue, panier-devis, formulaire. Aucune dépendance. */
{
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const racine = document.documentElement.dataset.racine || "";
  const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /* ---------- Stockage (localStorage avec repli en mémoire) ---------- */
  const memoire = {};
  const stock = {
    lire(cle, defaut) {
      try { const v = localStorage.getItem(cle); return v ? JSON.parse(v) : defaut; }
      catch (e) { return memoire[cle] ?? defaut; }
    },
    ecrire(cle, v) {
      try { localStorage.setItem(cle, JSON.stringify(v)); } catch (e) { memoire[cle] = v; }
    },
  };
  const session = {
    lire(cle) { try { return JSON.parse(sessionStorage.getItem(cle) || "null"); } catch (e) { return memoire["s:" + cle] ?? null; } },
    ecrire(cle, v) { try { sessionStorage.setItem(cle, JSON.stringify(v)); } catch (e) { memoire["s:" + cle] = v; } },
  };
  const CLE = "epi-devis-v1";
  const panier = () => stock.lire(CLE, []);
  const sauver = (lignes) => { stock.ecrire(CLE, lignes); majCompte(); };
  function majCompte() {
    const n = panier().length;
    $$("[data-compte]").forEach((el) => { el.textContent = n; el.hidden = n === 0; });
    $$("[data-compte-txt]").forEach((el) => { el.textContent = n ? `(${n})` : ""; });
  }
  majCompte();
  window.addEventListener("storage", (e) => { if (e.key === CLE) majCompte(); });

  /* ---------- Message éphémère ---------- */
  const toast = $("#toast");
  let minuteur;
  function annoncer(texte, lien) {
    if (!toast) return;
    $("[data-t]", toast).textContent = texte;
    const a = $("a", toast);
    if (a) a.hidden = !lien;
    toast.classList.add("vu");
    clearTimeout(minuteur);
    minuteur = setTimeout(() => toast.classList.remove("vu"), 4200);
  }

  /* ---------- Menu mobile ---------- */
  const burger = $(".burger");
  const menu = $("#menu");
  function fermerMenu() {
    if (!menu) return;
    menu.classList.remove("ouvert");
    burger?.setAttribute("aria-expanded", "false");
    document.body.classList.remove("verrou");
  }
  burger?.addEventListener("click", () => {
    const ouvert = !menu.classList.contains("ouvert");
    menu.classList.toggle("ouvert", ouvert);
    burger.setAttribute("aria-expanded", String(ouvert));
    document.body.classList.toggle("verrou", ouvert);
  });
  menu?.addEventListener("click", (e) => { if (e.target.closest("a")) fermerMenu(); });
  window.addEventListener("resize", () => { if (window.innerWidth >= 1000) fermerMenu(); });

  /* ---------- Menu déroulant « Catalogue » ---------- */
  const drop = $(".drop");
  if (drop) {
    const bouton = $("button", drop);
    let parSurvol = false; // ouvert par le survol : le clic qui suit le garde ouvert au lieu de le refermer
    const basculer = (etat) => { drop.classList.toggle("ouvert", etat); bouton.setAttribute("aria-expanded", String(etat)); if (!etat) parSurvol = false; };
    bouton.addEventListener("click", () => {
      if (parSurvol) { parSurvol = false; return; }
      basculer(!drop.classList.contains("ouvert"));
    });
    document.addEventListener("click", (e) => { if (!drop.contains(e.target)) basculer(false); });
    drop.addEventListener("focusout", (e) => { if (!drop.contains(e.relatedTarget)) basculer(false); });
    $$(".drop-p a", drop).forEach((a) => a.addEventListener("click", () => basculer(false)));
    if (matchMedia("(hover:hover)").matches) {
      let t;
      drop.addEventListener("mouseenter", () => { clearTimeout(t); if (!drop.classList.contains("ouvert")) { basculer(true); parSurvol = true; } });
      drop.addEventListener("mouseleave", () => { t = setTimeout(() => basculer(false), 160); });
    }
  }
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    fermerMenu();
    if (drop?.classList.contains("ouvert")) { drop.classList.remove("ouvert"); $("button", drop).setAttribute("aria-expanded", "false"); $("button", drop).focus(); }
  });

  /* ---------- Apparition au défilement ---------- */
  const aReveler = $$(".rv");
  if ("IntersectionObserver" in window && aReveler.length) {
    const io = new IntersectionObserver((entrees) => {
      entrees.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    aReveler.forEach((el) => io.observe(el));
    setTimeout(() => aReveler.forEach((el) => { if (el.getBoundingClientRect().top < innerHeight) el.classList.add("in"); }), 1800);
  } else {
    aReveler.forEach((el) => el.classList.add("in"));
  }

  /* ---------- Sélecteurs de quantité ---------- */
  function borner(input) {
    let v = parseInt(input.value, 10);
    if (!Number.isFinite(v) || v < 1) v = 1;
    if (v > 99999) v = 99999;
    input.value = v;
    return v;
  }
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-pas]");
    if (!b) return;
    const input = $("input", b.closest(".qte"));
    input.value = borner(input) + Number(b.dataset.pas);
    borner(input);
    input.dispatchEvent(new Event("change", { bubbles: true }));
  });

  /* ---------- Galerie de la fiche produit ---------- */
  const gMain = $(".g-main img");
  $$(".g-mini button").forEach((b) => {
    b.addEventListener("click", () => {
      if (!gMain) return;
      gMain.src = b.dataset.src;
      if (b.dataset.srcset) gMain.srcset = b.dataset.srcset; else gMain.removeAttribute("srcset");
      $$(".g-mini button").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    });
  });

  /* ---------- Ajout au devis ---------- */
  const ajout = $("#ajout");
  ajout?.addEventListener("submit", (e) => {
    e.preventDefault();
    const d = ajout.dataset;
    const choix = $("input[name=taille]:checked", ajout);
    const aTailles = !!$("input[name=taille]", ajout);
    const err = $("#err-taille");
    if (aTailles && !choix) {
      if (err) err.hidden = false;
      $("input[name=taille]", ajout).focus();
      return;
    }
    if (err) err.hidden = true;
    const qte = borner($("input[name=qte]", ajout));
    const taille = choix ? choix.value : "";
    const lignes = panier();
    const id = d.slug + "|" + taille;
    const existe = lignes.find((l) => l.id === id);
    if (existe) existe.qte = Math.min(99999, existe.qte + qte);
    else lignes.push({ id, slug: d.slug, ref: d.ref, nom: d.nom, taille, qte, img: d.img, url: d.url, unite: d.unite || "" });
    sauver(lignes);
    annoncer(`Ajouté au devis : ${d.ref || d.nom}${taille ? " · taille " + taille : ""} × ${qte}`, true);
  });

  /* ---------- Page devis ---------- */
  const zoneLignes = $("#lignes");
  function rendreLignes() {
    if (!zoneLignes) return;
    const lignes = panier();
    const vide = $("#devis-vide");
    const plein = $("#devis-plein");
    if (vide) vide.hidden = lignes.length > 0;
    if (plein) plein.hidden = lignes.length === 0;
    zoneLignes.innerHTML = lignes.map((l, i) => `
      <li>
        <img src="${esc(racine + l.img)}" alt="" width="76" height="76" loading="lazy">
        <div class="l-info">
          <span class="ref">${esc(l.ref || "Sans référence")}</span>
          <a href="${esc(racine + l.url)}">${esc(l.nom)}</a>
          ${l.taille ? `<span class="resultat">Taille : ${esc(l.taille)}</span>` : ""}
          <div class="l-actions">
            <div class="qte" role="group" aria-label="Quantité pour ${esc(l.ref || l.nom)}">
              <button type="button" data-pas="-1" aria-label="Diminuer">−</button>
              <input type="number" inputmode="numeric" min="1" value="${esc(l.qte)}" data-i="${i}" aria-label="Quantité">
              <button type="button" data-pas="1" aria-label="Augmenter">+</button>
            </div>
            ${l.unite ? `<span class="resultat">${esc(l.unite)}</span>` : ""}
            <button type="button" class="retirer" data-retirer="${i}">Retirer</button>
          </div>
        </div>
      </li>`).join("");
    const compteur = $("#nb-lignes");
    if (compteur) compteur.textContent = lignes.length === 1 ? "1 produit" : `${lignes.length} produits`;
  }
  if (zoneLignes) {
    rendreLignes();
    zoneLignes.addEventListener("change", (e) => {
      const input = e.target.closest("input[data-i]");
      if (!input) return;
      const lignes = panier();
      const l = lignes[Number(input.dataset.i)];
      if (l) { l.qte = borner(input); sauver(lignes); }
    });
    zoneLignes.addEventListener("click", (e) => {
      const b = e.target.closest("[data-retirer]");
      if (!b) return;
      const lignes = panier();
      lignes.splice(Number(b.dataset.retirer), 1);
      sauver(lignes);
      rendreLignes();
      annoncer("Produit retiré du devis", false);
    });
  }

  /* ---------- Envoi de la demande de devis ---------- */
  const form = $("#form-devis");
  const emailValide = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v || "");
  function resumeTexte(donnees, lignes) {
    const lien = (x) => { try { return new URL(racine + x.url, location.href).href; } catch (e) { return x.url; } };
    const l = lignes.map((x) => `- ${x.ref || "Sans référence"} · ${x.nom}${x.taille ? " · taille " + x.taille : ""} · quantité ${x.qte}${x.unite ? " (" + x.unite + ")" : ""}${x.ref ? "" : " · fiche : " + lien(x)}`).join("\n");
    return [
      "Demande de devis",
      "",
      `Nom : ${donnees.nom}`,
      `Société : ${donnees.societe || "-"}`,
      `E-mail : ${donnees.email}`,
      `Téléphone : ${donnees.telephone || "-"}`,
      "",
      "Produits :",
      l,
      "",
      "Message :",
      donnees.message || "-",
    ].join("\n");
  }
  form?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const lignes = panier();
    const alerte = $("#alerte-devis");
    const dire = (t) => { if (alerte) { alerte.textContent = t; alerte.hidden = !t; } };
    if (!lignes.length) { dire("Votre devis est vide : ajoutez au moins un produit depuis le catalogue."); return; }
    if (!form.reportValidity()) return;
    const fd = new FormData(form);
    if (fd.get("site_web")) return; // champ piège anti-robots
    const donnees = Object.fromEntries(["nom", "societe", "email", "telephone", "message"].map((k) => [k, String(fd.get(k) || "").trim()]));
    if (!emailValide(donnees.email)) { dire("Vérifiez l'adresse e-mail."); return; }
    const texte = resumeTexte(donnees, lignes);
    const endpoint = form.dataset.endpoint || "";
    const dest = form.dataset.email || "";
    const bouton = $("button[type=submit]", form);
    dire("");
    if (endpoint) {
      bouton.disabled = true;
      try {
        const r = await fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({ ...donnees, produits: lignes.map(({ ref, nom, taille, qte }) => ({ ref, nom, taille, qte })), resume: texte }),
        });
        if (!r.ok) throw new Error("HTTP " + r.status);
        session.ecrire("epi-envoi", { mode: "envoye", texte, email: dest });
        sauver([]);
        location.href = form.dataset.suite;
      } catch (err) {
        bouton.disabled = false;
        dire("L'envoi n'a pas abouti. Réessayez, ou contactez-nous directement" + (emailValide(dest) ? " à " + dest : "") + ".");
      }
      return;
    }
    session.ecrire("epi-envoi", { mode: emailValide(dest) ? "email" : "non-configure", texte, email: dest });
    location.href = form.dataset.suite;
  });

  /* ---------- Page de confirmation ---------- */
  const conf = $("#confirmation");
  if (conf) {
    const envoi = session.lire("epi-envoi");
    const bloc = (id) => { const el = $("#" + id); if (el) el.hidden = false; };
    if (!envoi) bloc("c-aucun");
    else {
      bloc("c-recap");
      $$("[data-recap]").forEach((el) => { el.textContent = envoi.texte; });
      if (envoi.mode === "envoye") bloc("c-envoye");
      else if (envoi.mode === "email") {
        bloc("c-email");
        $$("[data-email]").forEach((el) => { el.textContent = envoi.email; });
        const lien = $("#lien-mail");
        if (lien) lien.href = `mailto:${encodeURIComponent(envoi.email)}?subject=${encodeURIComponent("Demande de devis")}&body=${encodeURIComponent(envoi.texte)}`;
      } else bloc("c-non-configure");
    }
    $("#copier")?.addEventListener("click", async (e) => {
      try { await navigator.clipboard.writeText(envoi ? envoi.texte : ""); e.target.textContent = "Demande copiée"; }
      catch (err) { e.target.textContent = "Copie impossible : sélectionnez le texte"; }
    });
    $("#vider")?.addEventListener("click", () => { sauver([]); annoncer("Votre sélection a été vidée", false); });
  }

  /* ---------- Recherche et filtres du catalogue ---------- */
  const champRecherche = $("#recherche");
  const filtres = $$(".filtres button");
  const sansAccents = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  function filtrer() {
    const q = sansAccents((champRecherche?.value || "").trim());
    const actif = $(".filtres button[aria-pressed=true]");
    const filtre = actif ? actif.dataset.filtre : "";
    let n = 0;
    $$("[data-cherche]").forEach((li) => {
      const okTexte = !q || sansAccents(li.dataset.cherche).includes(q);
      const okFiltre = !filtre || (li.dataset.tags || "").split("|").includes(filtre);
      li.hidden = !(okTexte && okFiltre);
      if (!li.hidden) n++;
    });
    $$(".groupe").forEach((g) => { g.hidden = !$("[data-cherche]:not([hidden])", g); });
    const res = $("#nb-resultats");
    if (res) res.textContent = n === 1 ? "1 produit" : `${n} produits`;
    const vide = $("#aucun");
    if (vide) vide.hidden = n > 0;
  }
  champRecherche?.addEventListener("input", filtrer);
  filtres.forEach((b) => b.addEventListener("click", () => {
    filtres.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    filtrer();
  }));

  /* ---------- Prix lus dans data/products.json (modifiables sans régénérer) ---------- */
  const zonesPrix = $$("[data-prix]");
  if (zonesPrix.length && "fetch" in window) {
    fetch(racine + "data/products.json", { cache: "no-cache" })
      .then((r) => (r.ok ? r.json() : null))
      .then((donnees) => {
        if (!donnees) return;
        const fmt = new Intl.NumberFormat("fr-FR", { style: "currency", currency: donnees.devise || "EUR" });
        const parSlug = Object.fromEntries((donnees.produits || []).map((p) => [p.slug, p]));
        zonesPrix.forEach((el) => {
          const p = parSlug[el.dataset.prix];
          if (!p) return;
          const prix = typeof p.prix_ht === "number" && p.prix_ht > 0 ? p.prix_ht : null;
          el.classList.toggle("demande", !prix);
          el.textContent = prix ? `${fmt.format(prix)} HT${p.unite ? " / " + p.unite : ""}` : "Prix sur demande";
        });
      })
      .catch(() => {});
  }
}
