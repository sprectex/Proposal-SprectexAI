const titles = {
  overview: ["Admin Home", "Live email outreach insights for Sprectex AI"],
  admin: ["Admin Panel", "Select sending domain and from-email for campaigns"],
  campaigns: ["Campaigns", "Generate and manage targeted email campaigns"],
  prospects: ["Prospects / CSV", "Upload prospect lists instantly through CSV files"],
  "ai-compose": ["AI Compose", "Create personalized outreach emails using AI"],
  sequences: ["Sequences", "Automate cold and warm email sequences"],
  schedule: ["Scheduling", "Schedule emails based on optimized delivery timings"],
  agents: ["AI Agents", "Deploy AI agents to manage outreach workflows"],
  followups: ["Follow-Ups", "Automatically follow up with potential clients"],
  analytics: ["Analytics", "Track campaign performance and engagement"],
};

const insights = {
  totalPlanned: 5000,
  emailsSent: 3840,
  emailsRemaining: 1160,
  toSendToday: 320,
  sentToday: 186,
  remainingToday: 134,
  delivered: 3762,
  opened: 1768,
  replied: 348,
  bounced: 28,
  followUpsQueued: 214,
  followUpsDone: 912,
  activeCampaigns: 8,
  prospectsTotal: 3842,
};

const state = {
  view: "overview",
  activeDomainId: "dom1",
  activeSenderId: "s1",
  domains: [
    {
      id: "dom1",
      domain: "sprectexai.com",
      status: "Active",
      spf: true,
      dkim: true,
      dmarc: true,
      dailyLimit: 2000,
      sentToday: 420,
      reputation: "Excellent",
    },
    {
      id: "dom2",
      domain: "outreach.sprectexai.com",
      status: "Active",
      spf: true,
      dkim: true,
      dmarc: true,
      dailyLimit: 1500,
      sentToday: 180,
      reputation: "Good",
    },
    {
      id: "dom3",
      domain: "mail.geniuspartner.ng",
      status: "Active",
      spf: true,
      dkim: true,
      dmarc: false,
      dailyLimit: 800,
      sentToday: 95,
      reputation: "Warming",
    },
    {
      id: "dom4",
      domain: "hello.clientbrand.com",
      status: "Paused",
      spf: true,
      dkim: false,
      dmarc: false,
      dailyLimit: 500,
      sentToday: 0,
      reputation: "Setup",
    },
  ],
  senders: [
    { id: "s1", domainId: "dom1", name: "Sprectex Sales", email: "sales@sprectexai.com", role: "Sales", status: "Active" },
    { id: "s2", domainId: "dom1", name: "Sprectex Support", email: "hello@sprectexai.com", role: "General", status: "Active" },
    { id: "s3", domainId: "dom2", name: "Outreach Team", email: "outreach@outreach.sprectexai.com", role: "Cold Outreach", status: "Active" },
    { id: "s4", domainId: "dom2", name: "BD Desk", email: "bd@outreach.sprectexai.com", role: "Partnerships", status: "Active" },
    { id: "s5", domainId: "dom3", name: "Genius NG Sales", email: "sales@mail.geniuspartner.ng", role: "Local Sales", status: "Active" },
    { id: "s6", domainId: "dom3", name: "Genius NG Info", email: "info@mail.geniuspartner.ng", role: "General", status: "Active" },
    { id: "s7", domainId: "dom4", name: "Client Brand", email: "hello@hello.clientbrand.com", role: "White-label", status: "Paused" },
  ],
  prospects: [
    { name: "Aisha Okonkwo", email: "aisha@nubank.ng", company: "NuBank NG", industry: "Fintech", status: "New" },
    { name: "James Carter", email: "j.carter@logix.io", company: "LogiX", industry: "Logistics", status: "Engaged" },
    { name: "Maria Santos", email: "maria@healthplus.com", company: "HealthPlus", industry: "Healthcare", status: "Replied" },
    { name: "Omar Farouk", email: "omar@retailhub.ae", company: "RetailHub", industry: "Retail", status: "New" },
    { name: "Priya Mehta", email: "priya@talentwave.in", company: "TalentWave", industry: "Recruitment", status: "Warm" },
  ],
  campaigns: [
    { name: "Fintech Outreach Q3", type: "Cold", status: "Live", planned: 1500, sent: 1240, remaining: 260, open: "41%", reply: "8.2%", senderId: "s3" },
    { name: "Healthcare Warm Nurture", type: "Warm", status: "Live", planned: 900, sent: 680, remaining: 220, open: "52%", reply: "12.4%", senderId: "s1" },
    { name: "Logistics Demo Push", type: "Cold", status: "Scheduled", planned: 800, sent: 0, remaining: 800, open: "-", reply: "-", senderId: "s5" },
    { name: "Agency Partner Intro", type: "Warm", status: "Draft", planned: 400, sent: 0, remaining: 400, open: "-", reply: "-", senderId: "s4" },
  ],
};

function getDomain(id) {
  return state.domains.find((d) => d.id === id);
}

function getSender(id) {
  return state.senders.find((s) => s.id === id);
}

function getActiveDomain() {
  return getDomain(state.activeDomainId);
}

function getActiveSender() {
  return getSender(state.activeSenderId);
}

function sendersForDomain(domainId) {
  return state.senders.filter((s) => s.domainId === domainId);
}

function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(toast._t);
  toast._t = setTimeout(() => el.classList.remove("show"), 2600);
}

function badge(status) {
  const map = {
    Live: "badge-live",
    Draft: "badge-draft",
    Scheduled: "badge-warm",
    Paused: "badge-paused",
    Cold: "badge-cold",
    Warm: "badge-warm",
    New: "badge-draft",
    Engaged: "badge-warm",
    Replied: "badge-live",
    Done: "badge-live",
    Pending: "badge-warm",
  };
  return `<span class="badge ${map[status] || "badge-draft"}">${status}</span>`;
}

function pct(part, total) {
  if (!total) return 0;
  return Math.min(100, Math.round((part / total) * 100));
}

function check(text) {
  return `<li><span class="check">OK</span> ${text}</li>`;
}

function viewOverview() {
  const i = insights;
  const overallPct = pct(i.emailsSent, i.totalPlanned);
  const todayPct = pct(i.sentToday, i.toSendToday);

  return `
    <div class="hero-banner">
      <div>
        <h2>Admin Email Insights</h2>
        <p>
          See how many emails were sent, how many remain, and what still needs to be done today.
          This home screen is designed so any admin can understand outreach progress in one look.
        </p>
        <div class="hero-stats">
          <div class="hero-stat"><strong>${i.emailsSent.toLocaleString()}</strong><span>Emails sent</span></div>
          <div class="hero-stat"><strong>${i.emailsRemaining.toLocaleString()}</strong><span>Still remaining</span></div>
          <div class="hero-stat"><strong>${i.remainingToday}</strong><span>Left for today</span></div>
          <div class="hero-stat"><strong>${overallPct}%</strong><span>Plan completed</span></div>
        </div>
        <div class="pill-row">
          <button class="btn btn-primary btn-sm" data-view-jump="admin">Open Admin Panel</button>
          <button class="btn btn-outline btn-sm" data-view-jump="campaigns">Open Campaigns</button>
          <button class="btn btn-ghost btn-sm" data-view-jump="followups">Check Follow-Ups</button>
        </div>
      </div>
      <div class="hero-visual">
        <img src="assets/sprectex-logo.png" alt="Sprectex AI" />
      </div>
    </div>

    <div class="sending-banner mb-16">
      <div>
        <div class="kpi-label">Active Sending Account</div>
        <div class="sending-main">${getActiveSender()?.email || "-"}</div>
        <div class="card-muted">Domain: <b>${getActiveDomain()?.domain || "-"}</b> � Admin can change this in Admin Panel</div>
      </div>
      <button class="btn btn-primary" data-view-jump="admin">Change Domain / Email</button>
    </div>

    <div class="insight-guide mb-16">
      <div class="guide-item"><strong>1. Sent</strong> Emails already delivered to prospects</div>
      <div class="guide-item"><strong>2. Remaining</strong> Emails still left in the full plan</div>
      <div class="guide-item"><strong>3. Today Left</strong> How many more must go out today</div>
      <div class="guide-item"><strong>4. How it runs</strong> AI agents + sequences do the sending</div>
    </div>

    <div class="grid grid-4 mb-16">
      <div class="card kpi">
        <div class="kpi-label">Total Plan</div>
        <div class="kpi-value">${i.totalPlanned.toLocaleString()}</div>
        <div class="kpi-delta">Full outreach target</div>
      </div>
      <div class="card kpi">
        <div class="kpi-label">Emails Sent</div>
        <div class="kpi-value">${i.emailsSent.toLocaleString()}</div>
        <div class="kpi-delta">Already completed</div>
        <div class="mini-progress"><span style="width:${overallPct}%"></span></div>
      </div>
      <div class="card kpi">
        <div class="kpi-label">Emails Remaining</div>
        <div class="kpi-value">${i.emailsRemaining.toLocaleString()}</div>
        <div class="kpi-delta">Still to complete</div>
        <div class="mini-progress remain"><span style="width:${pct(i.emailsRemaining, i.totalPlanned)}%"></span></div>
      </div>
      <div class="card kpi">
        <div class="kpi-label">Left For Today</div>
        <div class="kpi-value">${i.remainingToday}</div>
        <div class="kpi-delta">of ${i.toSendToday} planned today</div>
        <div class="mini-progress"><span style="width:${todayPct}%"></span></div>
      </div>
    </div>

    <div class="grid grid-3 mb-16">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Today Progress</div>
          <span class="card-muted">${todayPct}% done</span>
        </div>
        <div class="big-progress">
          <div class="big-progress-track">
            <div class="big-progress-fill" style="width:${todayPct}%"></div>
          </div>
          <div class="big-progress-meta">
            <span><b>${i.sentToday}</b> sent today</span>
            <span><b>${i.remainingToday}</b> still to send</span>
          </div>
        </div>
        <p class="help-text">Admin tip: finish today's remaining emails before starting a new campaign.</p>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">Overall Plan</div>
          <span class="card-muted">${overallPct}% done</span>
        </div>
        <div class="big-progress">
          <div class="big-progress-track">
            <div class="big-progress-fill" style="width:${overallPct}%"></div>
          </div>
          <div class="big-progress-meta">
            <span><b>${i.emailsSent.toLocaleString()}</b> sent</span>
            <span><b>${i.emailsRemaining.toLocaleString()}</b> remaining</span>
          </div>
        </div>
        <p class="help-text">Total target is ${i.totalPlanned.toLocaleString()} emails across all live campaigns.</p>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">How Emails Are Sent</div>
          ${badge("Live")}
        </div>
        <ul class="simple-steps">
          <li><span>01</span> Admin uploads prospects (CSV)</li>
          <li><span>02</span> AI writes personalized emails</li>
          <li><span>03</span> Sequences schedule cold / warm sends</li>
          <li><span>04</span> AI agents send + auto follow up</li>
          <li><span>05</span> Analytics track opens and replies</li>
        </ul>
      </div>
    </div>

    <div class="grid grid-2 mb-16">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Engagement Snapshot</div>
          <span class="card-muted">From sent emails</span>
        </div>
        <div class="metric-row"><span>Delivered successfully</span><span>${i.delivered.toLocaleString()}</span></div>
        <div class="metric-row"><span>Opened by prospects</span><span>${i.opened.toLocaleString()}</span></div>
        <div class="metric-row"><span>Replied</span><span>${i.replied.toLocaleString()}</span></div>
        <div class="metric-row"><span>Bounced / failed</span><span>${i.bounced}</span></div>
        <div class="metric-row"><span>Follow-ups completed</span><span>${i.followUpsDone}</span></div>
        <div class="metric-row"><span>Follow-ups waiting</span><span>${i.followUpsQueued}</span></div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">What Admin Should Do Next</div>
        </div>
        <ul class="action-list">
          <li>
            <div>
              <strong>Send remaining today</strong>
              <p>${i.remainingToday} emails are still pending for today.</p>
            </div>
            <button class="btn btn-primary btn-sm" data-view-jump="schedule">Go Schedule</button>
          </li>
          <li>
            <div>
              <strong>Clear follow-up queue</strong>
              <p>${i.followUpsQueued} automatic follow-ups are waiting.</p>
            </div>
            <button class="btn btn-outline btn-sm" data-view-jump="followups">Open Queue</button>
          </li>
          <li>
            <div>
              <strong>Review live campaigns</strong>
              <p>${i.activeCampaigns} campaigns are running right now.</p>
            </div>
            <button class="btn btn-ghost btn-sm" data-view-jump="campaigns">View Campaigns</button>
          </li>
        </ul>
      </div>
    </div>

    <div class="card mb-16">
      <div class="card-header">
        <div class="card-title">Campaign Status - Sent vs Remaining</div>
        <span class="card-muted">Easy admin view</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Campaign</th>
              <th>Type</th>
              <th>Status</th>
              <th>Planned</th>
              <th>Sent</th>
              <th>Remaining</th>
              <th>Progress</th>
            </tr>
          </thead>
          <tbody>
            ${state.campaigns.map((c) => {
              const p = pct(c.sent, c.planned);
              return `
                <tr>
                  <td><strong>${c.name}</strong></td>
                  <td>${badge(c.type)}</td>
                  <td>${badge(c.status)}</td>
                  <td>${c.planned.toLocaleString()}</td>
                  <td>${c.sent.toLocaleString()}</td>
                  <td><strong>${c.remaining.toLocaleString()}</strong></td>
                  <td>
                    <div class="table-progress">
                      <div class="mini-progress"><span style="width:${p}%"></span></div>
                      <small>${p}%</small>
                    </div>
                  </td>
                </tr>`;
            }).join("")}
          </tbody>
        </table>
      </div>
    </div>

    <div class="grid grid-2">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Platform Features</div>
          <span class="card-muted">What this system can do</span>
        </div>
        <ul class="feature-list">
          ${[
            "Generate and manage targeted email campaigns",
            "Upload prospect lists instantly through CSV files",
            "Create personalized outreach emails using AI",
            "Automate cold and warm email sequences",
            "Schedule emails based on optimized delivery timings",
            "Deploy AI agents to manage outreach workflows",
            "Automatically follow up with potential clients",
            "Track campaign performance and engagement analytics",
            "Scale client acquisition without increasing manual workload",
          ].map(check).join("")}
        </ul>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">Business Benefits</div>
          <span class="card-muted">Why teams use it</span>
        </div>
        <ul class="benefit-list">
          ${[
            "Save hours spent on manual outreach",
            "Reach more potential clients consistently",
            "Improve response and conversion rates",
            "Build stronger sales pipelines",
            "Reduce repetitive sales tasks through AI automation",
            "Scale your agency growth with intelligent outreach",
          ].map(check).join("")}
        </ul>
        <div class="section-gap">
          <button class="btn btn-primary" data-view-jump="analytics">Open Full Analytics</button>
        </div>
      </div>
    </div>
  `;
}

function viewAdmin() {
  const activeDomain = getActiveDomain();
  const activeSender = getActiveSender();
  const domainSenders = sendersForDomain(state.activeDomainId);

  return `
    <div class="sending-banner mb-16">
      <div>
        <div class="kpi-label">Currently Selected For Sending</div>
        <div class="sending-main">${activeSender ? activeSender.email : "No sender selected"}</div>
        <div class="card-muted">
          Domain: <b>${activeDomain ? activeDomain.domain : "-"}</b>
          � Name: <b>${activeSender ? activeSender.name : "-"}</b>
          � Role: <b>${activeSender ? activeSender.role : "-"}</b>
        </div>
      </div>
      <div class="pill-row">
        ${badge(activeDomain?.status || "Paused")}
        ${badge("Live")}
      </div>
    </div>

    <div class="insight-guide mb-16">
      <div class="guide-item"><strong>Step 1</strong> Select which domain emails should go from</div>
      <div class="guide-item"><strong>Step 2</strong> Select the from-email on that domain</div>
      <div class="guide-item"><strong>Step 3</strong> Assign sender to each campaign if needed</div>
      <div class="guide-item"><strong>Step 4</strong> Save - all new sends use this selection</div>
    </div>

    <div class="grid grid-4 mb-16">
      <div class="card kpi"><div class="kpi-label">Domains</div><div class="kpi-value">${state.domains.length}</div><div class="kpi-delta">Connected</div></div>
      <div class="card kpi"><div class="kpi-label">From Emails</div><div class="kpi-value">${state.senders.length}</div><div class="kpi-delta">Available senders</div></div>
      <div class="card kpi"><div class="kpi-label">Active Domain</div><div class="kpi-value" style="font-size:16px;line-height:1.3;padding-top:8px">${activeDomain?.domain || "-"}</div></div>
      <div class="card kpi"><div class="kpi-label">Today Sent On Active</div><div class="kpi-value">${activeDomain?.sentToday || 0}</div><div class="kpi-delta">of ${activeDomain?.dailyLimit || 0} limit</div></div>
    </div>

    <div class="card mb-16">
      <div class="card-header">
        <div class="card-title">1) Select Sending Domain</div>
        <span class="card-muted">Admin chooses different domains here</span>
      </div>
      <div class="domain-grid">
        ${state.domains.map((d) => {
          const used = pct(d.sentToday, d.dailyLimit);
          const selected = d.id === state.activeDomainId;
          return `
            <button class="domain-card ${selected ? "selected" : ""} ${d.status === "Paused" ? "paused" : ""}" data-select-domain="${d.id}">
              <div class="domain-top">
                <strong>${d.domain}</strong>
                ${selected ? '<span class="badge badge-live">Selected</span>' : badge(d.status)}
              </div>
              <div class="domain-meta">
                <span>SPF ${d.spf ? "OK" : "NO"}</span>
                <span>DKIM ${d.dkim ? "OK" : "NO"}</span>
                <span>DMARC ${d.dmarc ? "OK" : "NO"}</span>
              </div>
              <div class="domain-meta">
                <span>Reputation: ${d.reputation}</span>
                <span>${d.sentToday}/${d.dailyLimit} today</span>
              </div>
              <div class="mini-progress"><span style="width:${used}%"></span></div>
              <div class="domain-action">${selected ? "Currently selected" : "Click to select this domain"}</div>
            </button>`;
        }).join("")}
      </div>
    </div>

    <div class="grid grid-2 mb-16">
      <div class="card">
        <div class="card-header">
          <div class="card-title">2) Select From-Email</div>
          <span class="card-muted">Emails on ${activeDomain?.domain || "selected domain"}</span>
        </div>
        <div class="sender-list">
          ${domainSenders.length ? domainSenders.map((s) => {
            const selected = s.id === state.activeSenderId;
            return `
              <button class="sender-row ${selected ? "selected" : ""}" data-select-sender="${s.id}">
                <div>
                  <strong>${s.name}</strong>
                  <div class="card-muted">${s.email}</div>
                  <div class="card-muted">Role: ${s.role}</div>
                </div>
                <div class="sender-right">
                  ${selected ? badge("Live") : badge(s.status)}
                  <span class="select-hint">${selected ? "Active sender" : "Select"}</span>
                </div>
              </button>`;
          }).join("") : `<p class="help-text">No from-email on this domain yet. Add a new email below.</p>`}
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <div class="card-title">3) Add Domain / From-Email</div>
        </div>
        <div class="form-grid">
          <div>
            <label>New Domain</label>
            <input id="new-domain" placeholder="example.com" />
          </div>
          <button class="btn btn-outline" id="btn-add-domain">Add Domain</button>
          <hr class="soft-hr" />
          <div>
            <label>Domain For New Email</label>
            <select id="new-sender-domain">
              ${state.domains.map((d) => `<option value="${d.id}" ${d.id === state.activeDomainId ? "selected" : ""}>${d.domain}</option>`).join("")}
            </select>
          </div>
          <div class="form-row">
            <div>
              <label>Sender Name</label>
              <input id="new-sender-name" placeholder="Sales Team" />
            </div>
            <div>
              <label>From Email</label>
              <input id="new-sender-email" placeholder="sales@example.com" />
            </div>
          </div>
          <div>
            <label>Role</label>
            <select id="new-sender-role">
              <option>Sales</option>
              <option>Cold Outreach</option>
              <option>Partnerships</option>
              <option>General</option>
              <option>Local Sales</option>
              <option>White-label</option>
            </select>
          </div>
          <button class="btn btn-primary" id="btn-add-sender">Add From-Email</button>
        </div>
      </div>
    </div>

    <div class="card mb-16">
      <div class="card-header">
        <div class="card-title">4) Assign Sender Per Campaign</div>
        <span class="card-muted">Each campaign can use a different from-email</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Campaign</th>
              <th>Status</th>
              <th>Current From-Email</th>
              <th>Change Sender</th>
            </tr>
          </thead>
          <tbody>
            ${state.campaigns.map((c, idx) => {
              const s = getSender(c.senderId);
              return `
                <tr>
                  <td><strong>${c.name}</strong></td>
                  <td>${badge(c.status)}</td>
                  <td>${s ? s.email : "-"}</td>
                  <td>
                    <select class="inline-select" data-campaign-sender="${idx}">
                      ${state.senders.map((sender) => `
                        <option value="${sender.id}" ${sender.id === c.senderId ? "selected" : ""}>
                          ${sender.email} (${getDomain(sender.domainId)?.domain || "-"})
                        </option>
                      `).join("")}
                    </select>
                  </td>
                </tr>`;
            }).join("")}
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <div class="card-header">
        <div class="card-title">Admin Rules</div>
      </div>
      <ul class="feature-list">
        ${[
          "Selected domain + from-email is used for default new sends",
          "Each campaign can use a different domain/email",
          "Paused domains cannot be used until activated",
          "SPF / DKIM / DMARC should be OK for better deliverability",
          "Daily send limit is shown per domain so admin can rotate domains",
        ].map(check).join("")}
      </ul>
    </div>
  `;
}

function viewCampaigns() {
  const rows = state.campaigns.map((c) => {
    const s = getSender(c.senderId);
    return `
    <tr>
      <td><strong>${c.name}</strong></td>
      <td>${badge(c.type)}</td>
      <td>${badge(c.status)}</td>
      <td>${s ? s.email : "-"}</td>
      <td>${c.planned.toLocaleString()}</td>
      <td>${c.sent.toLocaleString()}</td>
      <td><strong>${c.remaining.toLocaleString()}</strong></td>
      <td>${c.open}</td>
      <td>${c.reply}</td>
      <td><button class="btn btn-ghost btn-sm" data-action="view-campaign">Manage</button></td>
    </tr>
  `;
  }).join("");

  return `
    <div class="flex-between mb-16">
      <p class="card-muted">See planned, sent, remaining, and which from-email each campaign uses.</p>
      <div class="pill-row">
        <button class="btn btn-outline btn-sm" data-view-jump="admin">Change Sending Domain</button>
        <button class="btn btn-primary" id="btn-create-campaign">+ Create Campaign</button>
      </div>
    </div>
    <div class="sending-banner mb-16">
      <div>
        <div class="kpi-label">Default Sending Account</div>
        <div class="sending-main">${getActiveSender()?.email || "-"}</div>
        <div class="card-muted">Domain: <b>${getActiveDomain()?.domain || "-"}</b></div>
      </div>
      <button class="btn btn-primary" data-view-jump="admin">Admin Panel</button>
    </div>
    <div class="grid grid-4 mb-16">
      <div class="card kpi"><div class="kpi-label">Live</div><div class="kpi-value">2</div></div>
      <div class="card kpi"><div class="kpi-label">Scheduled</div><div class="kpi-value">1</div></div>
      <div class="card kpi"><div class="kpi-label">Drafts</div><div class="kpi-value">1</div></div>
      <div class="card kpi"><div class="kpi-label">Remaining Total</div><div class="kpi-value">1,680</div></div>
    </div>
    <div class="card">
      <div class="card-header">
        <div class="card-title">All Campaigns</div>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Campaign</th><th>Type</th><th>Status</th><th>From Email</th><th>Planned</th><th>Sent</th><th>Remaining</th><th>Open</th><th>Reply</th><th></th>
            </tr>
          </thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    </div>
  `;
}

function viewProspects() {
  const rows = state.prospects.map((p) => `
    <tr>
      <td><strong>${p.name}</strong></td>
      <td>${p.email}</td>
      <td>${p.company}</td>
      <td>${p.industry}</td>
      <td>${badge(p.status)}</td>
    </tr>
  `).join("");

  return `
    <div class="grid grid-2 mb-16">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Upload CSV Prospect List</div>
          <span class="card-muted">Instant import</span>
        </div>
        <div class="upload-zone" id="upload-zone">
          <strong>Drop CSV here or click to upload</strong>
          <span>Supports name, email, company, industry, title columns</span>
          <input type="file" id="csv-input" accept=".csv" hidden />
        </div>
        <div class="pill-row">
          <button class="btn btn-outline btn-sm" id="btn-sample-csv">Load Sample CSV</button>
          <button class="btn btn-ghost btn-sm" id="btn-clear-prospects">Reset List</button>
        </div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">Admin Import Guide</div>
        </div>
        <ul class="feature-list">
          ${[
            "Upload thousands of prospects in seconds",
            "Auto-map columns for name, email and company",
            "Remove duplicate emails before campaign launch",
            "Segment by industry, role, or region",
            "Sync lists directly into cold and warm sequences",
          ].map(check).join("")}
        </ul>
      </div>
    </div>
    <div class="card">
      <div class="card-header">
        <div class="card-title">Prospect Database</div>
        <span class="card-muted">${state.prospects.length} contacts shown</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Name</th><th>Email</th><th>Company</th><th>Industry</th><th>Status</th></tr>
          </thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    </div>
  `;
}

function viewAICompose() {
  return `
    <div class="grid grid-2">
      <div class="card">
        <div class="card-header">
          <div class="card-title">AI Email Generator</div>
          <span class="card-muted">Personalized at scale</span>
        </div>
        <div class="form-grid">
          <div class="form-row">
            <div>
              <label>Industry</label>
              <select id="ai-industry">
                <option>Fintech</option>
                <option>Healthcare</option>
                <option>Logistics</option>
                <option>Recruitment</option>
                <option>Retail</option>
                <option>Sports</option>
              </select>
            </div>
            <div>
              <label>Campaign Objective</label>
              <select id="ai-objective">
                <option>Book a demo</option>
                <option>Introduce product</option>
                <option>Partnership outreach</option>
                <option>Follow-up after event</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div>
              <label>Job Role</label>
              <input id="ai-role" value="Head of Sales" />
            </div>
            <div>
              <label>Tone</label>
              <select id="ai-tone">
                <option>Professional</option>
                <option>Consultative</option>
                <option>Direct</option>
                <option>Friendly</option>
              </select>
            </div>
          </div>
          <div>
            <label>Prospect / Company Context</label>
            <textarea id="ai-context">Growing logistics company expanding across West Africa. Interested in AI automation for client outreach.</textarea>
          </div>
          <button class="btn btn-primary" id="btn-generate-email">Generate Personalized Email</button>
        </div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">AI Output Preview</div>
          <button class="btn btn-ghost btn-sm" id="btn-copy-email">Copy</button>
        </div>
        <div class="ai-preview" id="ai-preview">
          <span class="subject">Subject: Scaling outreach with AI for your team</span>
Click Generate to create a personalized email based on industry, role, and campaign objective.

AI will craft subject lines, body content, and personalization tokens ready for your sequence.
        </div>
        <div class="pill-row">
          <span class="pill active">Subject optimized</span>
          <span class="pill active">Personalization</span>
          <span class="pill active">CTA included</span>
        </div>
      </div>
    </div>
  `;
}

function viewSequences() {
  return `
    <div class="grid grid-2 mb-16">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Cold Email Sequence</div>
          ${badge("Cold")}
        </div>
        <div class="timeline">
          <div class="timeline-item">
            <div class="timeline-day">Day 1</div>
            <div class="timeline-body">
              <h4>Initial Outreach</h4>
              <p>Personalized intro based on industry and pain point. Soft CTA for a 15-min demo.</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-day">Day 3</div>
            <div class="timeline-body">
              <h4>Value Follow-Up</h4>
              <p>Share a relevant case insight or outcome metric. Keep it short.</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-day">Day 7</div>
            <div class="timeline-body">
              <h4>Social Proof</h4>
              <p>Mention similar companies and offer a one-click booking link.</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-day">Day 14</div>
            <div class="timeline-body">
              <h4>Final Close</h4>
              <p>Polite close-out with door left open for future timing.</p>
            </div>
          </div>
        </div>
        <div class="mt-8">
          <button class="btn btn-primary btn-sm" data-action="activate-cold">Activate Cold Sequence</button>
        </div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">Warm Email Sequence</div>
          ${badge("Warm")}
        </div>
        <div class="timeline">
          <div class="timeline-item">
            <div class="timeline-day">Day 1</div>
            <div class="timeline-body">
              <h4>Re-Engage</h4>
              <p>Reference previous interest, demo, or event conversation.</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-day">Day 4</div>
            <div class="timeline-body">
              <h4>Offer Next Step</h4>
              <p>Propose tailored walkthrough or pilot for their team.</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-day">Day 8</div>
            <div class="timeline-body">
              <h4>Resource Drop</h4>
              <p>Send checklist / ROI snapshot relevant to their industry.</p>
            </div>
          </div>
          <div class="timeline-item">
            <div class="timeline-day">Day 12</div>
            <div class="timeline-body">
              <h4>Decision Nudge</h4>
              <p>Confirm interest and move warm leads into sales pipeline.</p>
            </div>
          </div>
        </div>
        <div class="mt-8">
          <button class="btn btn-primary btn-sm" data-action="activate-warm">Activate Warm Sequence</button>
        </div>
      </div>
    </div>
  `;
}

function viewSchedule() {
  const days = [
    ["Mon", "9:30 AM", true],
    ["Tue", "10:00 AM", true],
    ["Wed", "2:00 PM", false],
    ["Thu", "9:00 AM", true],
    ["Fri", "11:00 AM", true],
    ["Sat", "-", false],
    ["Sun", "-", false],
  ];
  return `
    <div class="card mb-16">
      <div class="card-header">
        <div class="card-title">Optimized Delivery Windows</div>
        <span class="card-muted">AI-recommended send times</span>
      </div>
      <p class="card-muted mb-16">Schedule campaigns around peak open windows for each region and industry.</p>
      <div class="slots">
        ${days.map(([d, t, on]) => `
          <div class="slot ${on ? "active" : ""}">
            <strong>${d}</strong>
            <em>${t}</em>
          </div>
        `).join("")}
      </div>
    </div>
    <div class="grid grid-2">
      <div class="card">
        <div class="card-header"><div class="card-title">Schedule New Send</div></div>
        <div class="form-grid">
          <div>
            <label>Campaign</label>
            <select>
              <option>Fintech Outreach Q3</option>
              <option>Healthcare Warm Nurture</option>
              <option>Logistics Demo Push</option>
            </select>
          </div>
          <div class="form-row">
            <div>
              <label>Date</label>
              <input type="date" value="2026-07-21" />
            </div>
            <div>
              <label>Time</label>
              <input type="time" value="09:30" />
            </div>
          </div>
          <div>
            <label>Timezone</label>
            <select>
              <option>Africa/Lagos (WAT)</option>
              <option>Asia/Karachi (PKT)</option>
              <option>UTC</option>
              <option>America/New_York (EST)</option>
            </select>
          </div>
          <button class="btn btn-primary" id="btn-schedule">Schedule Send</button>
        </div>
      </div>
      <div class="card">
        <div class="card-header"><div class="card-title">Admin Timing Guide</div></div>
        <ul class="feature-list">
          ${[
            "Best opens: Tue to Thu, 9 to 11 AM local time",
            "Avoid weekends for B2B cold outreach",
            "Stagger sends to protect domain reputation",
            "Auto-pause on holidays / low engagement windows",
          ].map(check).join("")}
        </ul>
      </div>
    </div>
  `;
}

function viewAgents() {
  const agents = [
    { id: "OA", name: "Outreach Agent", role: "Personalizes and queues cold emails", load: 78 },
    { id: "FA", name: "Follow-Up Agent", role: "Runs Day 3 / 7 / 14 sequences", load: 64 },
    { id: "IA", name: "Inbox Agent", role: "Flags replies and intent signals", load: 52 },
    { id: "SA", name: "Scheduler Agent", role: "Optimizes send windows", load: 41 },
    { id: "AA", name: "Analytics Agent", role: "Tracks opens, clicks, replies", load: 88 },
  ];
  return `
    <div class="mb-16">
      <p class="card-muted">AI agents manage outreach workflows from first touch to follow-up so admin work stays light.</p>
    </div>
    <div class="grid grid-3">
      ${agents.map((a) => `
        <div class="card agent-card">
          <div class="agent-top">
            <div class="agent-avatar">${a.id}</div>
            <div class="agent-meta">
              <h3>${a.name}</h3>
              <p>${a.role}</p>
            </div>
          </div>
          <div>
            <div class="flex-between" style="margin-bottom:6px">
              <span class="card-muted">Workload</span>
              <span class="card-muted">${a.load}%</span>
            </div>
            <div class="progress"><span style="width:${a.load}%"></span></div>
          </div>
          <button class="btn btn-outline btn-sm" data-action="agent-run" data-name="${a.name}">Run Agent</button>
        </div>
      `).join("")}
    </div>
    <div class="card section-gap">
      <div class="card-header">
        <div class="card-title">Workflow Automation</div>
        ${badge("Live")}
      </div>
      <ul class="feature-list">
        ${[
          "Agents generate, send, and follow up without manual effort",
          "Human review available before high-value sends",
          "Auto-route positive replies to your sales pipeline",
          "Scale client acquisition without increasing headcount",
        ].map(check).join("")}
      </ul>
    </div>
  `;
}

function viewFollowups() {
  return `
    <div class="grid grid-2 mb-16">
      <div class="card kpi">
        <div class="kpi-label">Queued Follow-Ups</div>
        <div class="kpi-value">214</div>
        <div class="kpi-delta">Waiting in next 48 hours</div>
      </div>
      <div class="card kpi">
        <div class="kpi-label">Auto-Sent Today</div>
        <div class="kpi-value">67</div>
        <div class="kpi-delta">Up 18% vs yesterday</div>
      </div>
    </div>
    <div class="card">
      <div class="card-header">
        <div class="card-title">Automatic Follow-Up Queue</div>
        <button class="btn btn-primary btn-sm" id="btn-process-followups">Process Queue</button>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Prospect</th><th>Campaign</th><th>Step</th><th>Send At</th><th>Status</th></tr>
          </thead>
          <tbody>
            <tr>
              <td>Aisha Okonkwo</td><td>Fintech Outreach Q3</td><td>Day 3 Follow-Up</td><td>Today 10:00</td>
              <td>${badge("Scheduled")}</td>
            </tr>
            <tr>
              <td>James Carter</td><td>Logistics Demo Push</td><td>Day 7 Follow-Up</td><td>Today 14:30</td>
              <td>${badge("Scheduled")}</td>
            </tr>
            <tr>
              <td>Priya Mehta</td><td>Healthcare Warm Nurture</td><td>Day 4 Re-Engage</td><td>Tomorrow 09:00</td>
              <td>${badge("Warm")}</td>
            </tr>
            <tr>
              <td>Omar Farouk</td><td>Fintech Outreach Q3</td><td>Day 14 Final</td><td>Jul 22 11:00</td>
              <td>${badge("Draft")}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  `;
}

function viewAnalytics() {
  const heights = [45, 62, 58, 80, 72, 90, 68];
  const labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
  return `
    <div class="grid grid-4 mb-16">
      <div class="card kpi"><div class="kpi-label">Sent</div><div class="kpi-value">3,840</div><div class="kpi-delta">Up 14%</div></div>
      <div class="card kpi"><div class="kpi-label">Remaining</div><div class="kpi-value">1,160</div><div class="kpi-delta">Still in plan</div></div>
      <div class="card kpi"><div class="kpi-label">Open Rate</div><div class="kpi-value">46%</div><div class="kpi-delta">Up 3.2 pts</div></div>
      <div class="card kpi"><div class="kpi-label">Reply Rate</div><div class="kpi-value">9.1%</div><div class="kpi-delta">Up 0.8 pts</div></div>
    </div>
    <div class="grid grid-2">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Weekly Sends</div>
          <span class="card-muted">Last 7 days</span>
        </div>
        <div class="bars">
          ${heights.map((h, i) => `
            <div class="bar-col">
              <div class="bar" style="height:${h}%"></div>
              <div class="bar-label">${labels[i]}</div>
            </div>
          `).join("")}
        </div>
      </div>
      <div class="card">
        <div class="card-header">
          <div class="card-title">Engagement Breakdown</div>
        </div>
        <div class="metric-row"><span>Delivered</span><span>98.2%</span></div>
        <div class="metric-row"><span>Opened</span><span>46.0%</span></div>
        <div class="metric-row"><span>Clicked</span><span>12.0%</span></div>
        <div class="metric-row"><span>Replied</span><span>9.1%</span></div>
        <div class="metric-row"><span>Meetings Booked</span><span>38</span></div>
        <div class="metric-row"><span>Unsubscribed</span><span>0.4%</span></div>
      </div>
    </div>
    <div class="card section-gap">
      <div class="card-header">
        <div class="card-title">Campaign Performance</div>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Campaign</th><th>Sent</th><th>Remaining</th><th>Open</th><th>Reply</th><th>Meetings</th></tr>
          </thead>
          <tbody>
            <tr><td>Fintech Outreach Q3</td><td>1,240</td><td>260</td><td>41%</td><td>8.2%</td><td>14</td></tr>
            <tr><td>Healthcare Warm Nurture</td><td>680</td><td>220</td><td>52%</td><td>12.4%</td><td>11</td></tr>
            <tr><td>Agency Partner Intro</td><td>410</td><td>0</td><td>48%</td><td>10.1%</td><td>7</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  `;
}

const views = {
  overview: viewOverview,
  admin: viewAdmin,
  campaigns: viewCampaigns,
  prospects: viewProspects,
  "ai-compose": viewAICompose,
  sequences: viewSequences,
  schedule: viewSchedule,
  agents: viewAgents,
  followups: viewFollowups,
  analytics: viewAnalytics,
};

function render(view) {
  state.view = view;
  const [title, sub] = titles[view];
  document.getElementById("page-title").textContent = title;
  document.getElementById("page-subtitle").textContent = sub;
  document.getElementById("content").innerHTML = views[view]();
  document.getElementById("content").style.animation = "none";
  void document.getElementById("content").offsetWidth;
  document.getElementById("content").style.animation = "";

  document.querySelectorAll(".nav-item").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === view);
  });

  bindViewEvents(view);
  document.getElementById("sidebar").classList.remove("open");
}

function bindViewEvents(view) {
  document.querySelectorAll("[data-view-jump]").forEach((btn) => {
    btn.addEventListener("click", () => render(btn.dataset.viewJump));
  });

  if (view === "admin") {
    document.querySelectorAll("[data-select-domain]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const domainId = btn.dataset.selectDomain;
        const domain = getDomain(domainId);
        if (domain?.status === "Paused") {
          toast("This domain is paused. Activate it before selecting.");
          return;
        }
        state.activeDomainId = domainId;
        const firstSender = sendersForDomain(domainId).find((s) => s.status === "Active");
        if (firstSender) state.activeSenderId = firstSender.id;
        toast("Domain selected: " + domain.domain);
        render("admin");
      });
    });

    document.querySelectorAll("[data-select-sender]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sender = getSender(btn.dataset.selectSender);
        if (!sender || sender.status === "Paused") {
          toast("This from-email is paused.");
          return;
        }
        state.activeSenderId = sender.id;
        state.activeDomainId = sender.domainId;
        toast("From-email selected: " + sender.email);
        render("admin");
      });
    });

    document.querySelectorAll("[data-campaign-sender]").forEach((sel) => {
      sel.addEventListener("change", () => {
        const idx = Number(sel.dataset.campaignSender);
        state.campaigns[idx].senderId = sel.value;
        const s = getSender(sel.value);
        toast(state.campaigns[idx].name + " will send from " + (s?.email || "-"));
      });
    });

    document.getElementById("btn-add-domain")?.addEventListener("click", () => {
      const value = (document.getElementById("new-domain")?.value || "").trim().toLowerCase();
      if (!value || !value.includes(".")) {
        toast("Enter a valid domain like example.com");
        return;
      }
      if (state.domains.some((d) => d.domain === value)) {
        toast("Domain already exists");
        return;
      }
      const id = "dom" + (state.domains.length + 1);
      state.domains.push({
        id,
        domain: value,
        status: "Active",
        spf: false,
        dkim: false,
        dmarc: false,
        dailyLimit: 500,
        sentToday: 0,
        reputation: "Setup",
      });
      state.activeDomainId = id;
      toast("Domain added: " + value);
      render("admin");
    });

    document.getElementById("btn-add-sender")?.addEventListener("click", () => {
      const domainId = document.getElementById("new-sender-domain")?.value;
      const name = (document.getElementById("new-sender-name")?.value || "").trim();
      const email = (document.getElementById("new-sender-email")?.value || "").trim().toLowerCase();
      const role = document.getElementById("new-sender-role")?.value || "General";
      const domain = getDomain(domainId);
      if (!name || !email || !email.includes("@")) {
        toast("Enter sender name and valid from-email");
        return;
      }
      if (domain && !email.endsWith("@" + domain.domain) && !email.includes(domain.domain)) {
        toast("Warning: email domain should match selected domain");
      }
      const id = "s" + (state.senders.length + 1);
      state.senders.push({ id, domainId, name, email, role, status: "Active" });
      state.activeDomainId = domainId;
      state.activeSenderId = id;
      toast("From-email added and selected: " + email);
      render("admin");
    });
  }

  if (view === "campaigns") {
    document.getElementById("btn-create-campaign")?.addEventListener("click", () => {
      state.campaigns.unshift({
        name: "New AI Campaign " + (state.campaigns.length + 1),
        type: "Cold",
        status: "Draft",
        planned: 500,
        sent: 0,
        remaining: 500,
        open: "-",
        reply: "-",
        senderId: state.activeSenderId,
      });
      toast("Campaign draft created with active from-email");
      render("campaigns");
    });
    document.querySelectorAll("[data-action='view-campaign']").forEach((b) => {
      b.addEventListener("click", () => toast("Opening campaign workspace"));
    });
  }

  if (view === "prospects") {
    const zone = document.getElementById("upload-zone");
    const input = document.getElementById("csv-input");
    zone?.addEventListener("click", () => input.click());
    zone?.addEventListener("dragover", (e) => { e.preventDefault(); zone.classList.add("dragover"); });
    zone?.addEventListener("dragleave", () => zone.classList.remove("dragover"));
    zone?.addEventListener("drop", (e) => {
      e.preventDefault();
      zone.classList.remove("dragover");
      handleCSV(e.dataTransfer.files[0]);
    });
    input?.addEventListener("change", () => handleCSV(input.files[0]));
    document.getElementById("btn-sample-csv")?.addEventListener("click", () => {
      state.prospects.push(
        { name: "Chinonso Ade", email: "c.ade@paystack.demo", company: "PayStack Demo", industry: "Fintech", status: "New" },
        { name: "Elena Rossi", email: "elena@supplyai.eu", company: "SupplyAI", industry: "Supply Chain", status: "New" },
      );
      toast("Sample prospects imported from CSV");
      render("prospects");
    });
    document.getElementById("btn-clear-prospects")?.addEventListener("click", () => {
      state.prospects = state.prospects.slice(0, 5);
      toast("Prospect list reset");
      render("prospects");
    });
  }

  if (view === "ai-compose") {
    document.getElementById("btn-generate-email")?.addEventListener("click", generateEmail);
    document.getElementById("btn-copy-email")?.addEventListener("click", () => {
      const text = document.getElementById("ai-preview")?.innerText || "";
      navigator.clipboard?.writeText(text);
      toast("Email copied to clipboard");
    });
  }

  if (view === "sequences") {
    document.querySelectorAll("[data-action='activate-cold']").forEach((b) =>
      b.addEventListener("click", () => toast("Cold sequence activated"))
    );
    document.querySelectorAll("[data-action='activate-warm']").forEach((b) =>
      b.addEventListener("click", () => toast("Warm sequence activated"))
    );
  }

  if (view === "schedule") {
    document.getElementById("btn-schedule")?.addEventListener("click", () =>
      toast("Campaign scheduled at optimized delivery time")
    );
  }

  if (view === "agents") {
    document.querySelectorAll("[data-action='agent-run']").forEach((b) => {
      b.addEventListener("click", () => toast(b.dataset.name + " is running"));
    });
  }

  if (view === "followups") {
    document.getElementById("btn-process-followups")?.addEventListener("click", () =>
      toast("Follow-up queue processed by AI agents")
    );
  }
}

function handleCSV(file) {
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const text = String(reader.result || "");
    const lines = text.split(/\r?\n/).filter(Boolean).slice(1, 21);
    let added = 0;
    lines.forEach((line) => {
      const parts = line.split(",").map((s) => s.trim().replace(/^"|"$/g, ""));
      if (parts.length >= 2 && parts[1].includes("@")) {
        state.prospects.unshift({
          name: parts[0] || "Prospect",
          email: parts[1],
          company: parts[2] || "-",
          industry: parts[3] || "General",
          status: "New",
        });
        added++;
      }
    });
    toast(added ? ("Imported " + added + " prospects from " + file.name) : ("File received: " + file.name + " (demo mode)"));
    if (!added) {
      state.prospects.unshift({
        name: "CSV Import Demo",
        email: "lead@" + file.name.replace(/\.csv$/i, "") + ".demo",
        company: "Imported Co",
        industry: "General",
        status: "New",
      });
    }
    render("prospects");
  };
  reader.readAsText(file);
}

function generateEmail() {
  const industry = document.getElementById("ai-industry").value;
  const objective = document.getElementById("ai-objective").value;
  const role = document.getElementById("ai-role").value;
  const tone = document.getElementById("ai-tone").value;
  const context = document.getElementById("ai-context").value;

  const subjects = {
    "Book a demo": "Quick idea for your " + industry + " outreach - 15 mins",
    "Introduce product": "Introducing Sprectex AI for " + industry + " teams",
    "Partnership outreach": "Partnership idea for " + industry + " growth",
    "Follow-up after event": "Great connecting - next step for your " + industry + " goals",
  };

  const body =
    "Hi {{first_name}},\n\n" +
    "I noticed you are leading as " + role + " in the " + industry + " space. " + context + "\n\n" +
    "At Sprectex AI, we help teams automate personalized email outreach - cold and warm sequences, AI-written messages, smart scheduling, and auto follow-ups - so you can scale client acquisition without adding manual workload.\n\n" +
    "Would you be open to a short conversation to " + objective.toLowerCase() + "\n\n" +
    "Best regards,\n{{sender_name}}\nSprectex AI\nsales@sprectexai.com\n\n" +
    "[" + tone + " tone - AI-personalized - Demo ready]";

  document.getElementById("ai-preview").innerHTML =
    '<span class="subject">Subject: ' + (subjects[objective] || subjects["Book a demo"]) + "</span>" +
    body.replace(/\n/g, "<br/>");
  toast("Personalized email generated with AI");
}

document.querySelectorAll(".nav-item").forEach((btn) => {
  btn.addEventListener("click", () => render(btn.dataset.view));
});

document.getElementById("btn-menu")?.addEventListener("click", () => {
  document.getElementById("sidebar").classList.toggle("open");
});

document.querySelectorAll("[data-view-jump]").forEach((btn) => {
  btn.addEventListener("click", () => render(btn.dataset.viewJump));
});

/* ?? Chatbot + Compose Email (Close closes BOTH) ?? */
function fillComposeFromOptions() {
  const sel = document.getElementById("compose-from");
  if (!sel) return;
  sel.innerHTML = state.senders
    .filter((s) => s.status === "Active")
    .map((s) => {
      const selected = s.id === state.activeSenderId ? "selected" : "";
      return `<option value="${s.id}" ${selected}>${s.email}</option>`;
    })
    .join("");
}

function openAssist() {
  const overlay = document.getElementById("assist-overlay");
  if (!overlay) return;
  fillComposeFromOptions();
  overlay.classList.remove("hidden");
  document.getElementById("float-actions")?.classList.add("hidden");
  document.getElementById("chat-input")?.focus();
}

function closeAssist() {
  const overlay = document.getElementById("assist-overlay");
  if (!overlay) return;
  // Close BOTH chatbot panel and compose email panel together
  overlay.classList.add("hidden");
  document.getElementById("float-actions")?.classList.remove("hidden");
}

function appendChat(text, who) {
  const box = document.getElementById("chat-messages");
  if (!box) return;
  const div = document.createElement("div");
  div.className = "chat-bubble " + who;
  div.textContent = text;
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}

function botReply(userText) {
  const t = userText.toLowerCase();
  let reply = "I can help with domain selection, from-email setup, campaigns, follow-ups, and composing emails.";
  if (t.includes("domain") || t.includes("email")) {
    reply = "Open the Admin Panel to select a domain and from-email. Currently active: " + (getActiveSender()?.email || "-");
  } else if (t.includes("campaign")) {
    reply = "On the Campaigns page you can see planned, sent, and remaining emails. New campaigns use the active from-email by default.";
  } else if (t.includes("follow")) {
    reply = "The Follow-Ups queue shows pending automatic replies. Use Process Queue to clear them.";
  } else if (t.includes("compose") || t.includes("write")) {
    reply = "Use the Compose Email panel on the right. Click Fill with AI to generate a draft.";
  }
  appendChat(reply, "bot");
}

document.getElementById("btn-open-assist")?.addEventListener("click", openAssist);
document.getElementById("btn-close-assist")?.addEventListener("click", closeAssist);
document.getElementById("assist-backdrop")?.addEventListener("click", closeAssist);

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") closeAssist();
});

document.getElementById("btn-chat-send")?.addEventListener("click", () => {
  const input = document.getElementById("chat-input");
  const text = (input?.value || "").trim();
  if (!text) return;
  appendChat(text, "user");
  input.value = "";
  setTimeout(() => botReply(text), 350);
});

document.getElementById("chat-input")?.addEventListener("keydown", (e) => {
  if (e.key === "Enter") document.getElementById("btn-chat-send")?.click();
});

document.getElementById("btn-compose-ai")?.addEventListener("click", () => {
  const sender = getSender(document.getElementById("compose-from")?.value) || getActiveSender();
  document.getElementById("compose-subject").value = "Quick idea for your team - Sprectex AI outreach";
  document.getElementById("compose-body").value =
    "Hi,\n\nI wanted to share how Sprectex AI can automate personalized cold and warm email outreach for your team.\n\nWould you be open to a short demo this week?\n\nBest regards,\n" +
    (sender?.name || "Sprectex Sales") +
    "\n" +
    (sender?.email || "sales@sprectexai.com");
  toast("Compose email filled with AI draft");
});

document.getElementById("btn-compose-send")?.addEventListener("click", () => {
  const to = document.getElementById("compose-to")?.value || "";
  const subject = document.getElementById("compose-subject")?.value || "";
  if (!to || !subject) {
    toast("Please fill To and Subject");
    return;
  }
  toast("Demo email queued from selected account");
  closeAssist();
});

render("overview");
