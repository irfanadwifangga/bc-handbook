import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

const site =
  process.env.SITE_URL ||
  (process.env.VERCEL_PROJECT_PRODUCTION_URL
    ? 'https://' + process.env.VERCEL_PROJECT_PRODUCTION_URL
    : undefined);

export default defineConfig({
  ...(site ? { site } : {}),
  integrations: [
    starlight({
      title: 'BC Handbook',
      customCss: ['./src/styles/custom.css'],
      components: {
        Search: './src/components/Search.astro',
        PageTitle: './src/components/PageTitle.astro',
        SocialIcons: './src/components/HeaderLinks.astro',
        Footer: './src/components/Footer.astro',
      },
      sidebar: [
        { label: 'Mulai', link: '/' },
        { label: 'Orientasi', items: [{ autogenerate: { directory: '00-orientasi' } }] },
        { label: 'Basic', items: [{ autogenerate: { directory: '01-basic' } }] },
        { label: 'Intermediate', items: [{ autogenerate: { directory: '02-intermediate' } }] },
        {
          label: 'Expert',
          items: [
            { label: 'Expert', slug: '03-expert' },
            { label: 'Business Analysis', items: [{ autogenerate: { directory: '03-expert/business-analysis' } }] },
            { label: 'Integrasi & API', items: [{ autogenerate: { directory: '03-expert/integrasi-api' } }] },
            { label: 'Admin & DevOps', items: [{ autogenerate: { directory: '03-expert/admin-devops' } }] },
          ],
        },
        {
          label: 'AL Developer',
          items: [
            { label: 'Jalur AL Developer', slug: '04-al-developer' },
            { label: 'AL-1 Fundamentals', items: [{ autogenerate: { directory: '04-al-developer/al-1-fundamentals' } }] },
            { label: 'AL-2 Intermediate', items: [{ autogenerate: { directory: '04-al-developer/al-2-intermediate' } }] },
            { label: 'AL-3 Advanced', items: [{ autogenerate: { directory: '04-al-developer/al-3-advanced' } }] },
          ],
        },
        { label: 'Modul Opsional', items: [{ autogenerate: { directory: '05-modul-opsional' } }] },
        {
          label: 'Cheatsheets',
          items: [
            { label: 'Ringkasan Cheatsheets', slug: 'cheatsheets' },
            {
              label: 'Operasional & Setup',
              items: [
                { label: 'Navigasi & Shortcut', slug: 'cheatsheets/01-navigasi-shortcut' },
                { label: 'Alur Dokumen', slug: 'cheatsheets/02-alur-dokumen' },
                { label: 'Ledger Entries Map', slug: 'cheatsheets/03-ledger-entries-map' },
                { label: 'Posting Groups Matrix', slug: 'cheatsheets/04-posting-groups-matrix' },
                { label: 'Setup Checklist', slug: 'cheatsheets/06-setup-checklist' },
                { label: 'Configuration Worksheet / RapidStart', slug: 'cheatsheets/14-configuration-worksheet' },
                { label: 'Cutover Saldo Awal', slug: 'cheatsheets/23-cutover-saldo-awal' },
                { label: 'Pre-Upload Data Checklist', slug: 'cheatsheets/24-pre-upload-data' },
                { label: 'Pre-Posting Checklist', slug: 'cheatsheets/07-pre-posting-checklist' },
                { label: 'Troubleshooting Error Umum', slug: 'cheatsheets/05-troubleshooting-error' },
                { label: 'Nomor Objek Penting', slug: 'cheatsheets/08-nomor-objek-penting' },
              ],
            },
            {
              label: 'Business Analysis & Rilis',
              items: [
                { label: 'Process Mapping', slug: 'cheatsheets/16-process-mapping' },
                { label: 'Gap-Fit Analysis Template', slug: 'cheatsheets/15-gap-fit-analysis' },
                { label: 'Release & Upgrade Checklist', slug: 'cheatsheets/12-release-upgrade-checklist' },
                { label: 'AI/Agent Safety Checklist', slug: 'cheatsheets/13-ai-agent-safety-checklist' },
              ],
            },
            {
              label: 'Integrasi & API',
              items: [
                { label: 'API & OData', slug: 'cheatsheets/09-api-odata' },
                { label: 'AL untuk Integrasi', slug: 'cheatsheets/10-al' },
                { label: 'Power Automate × BC', slug: 'cheatsheets/25-power-automate' },
              ],
            },
            {
              label: 'AL Developer',
              items: [
                { label: 'AL Project & app.json', slug: 'cheatsheets/17-al-project' },
                { label: 'AL Sintaks & Tipe Data', slug: 'cheatsheets/18-al-syntax' },
                { label: 'AL Record & Filter', slug: 'cheatsheets/19-al-record-filter' },
                { label: 'AL Event & Pola Ekstensi', slug: 'cheatsheets/20-al-event-pola' },
                { label: 'AL Testing & Debugging', slug: 'cheatsheets/21-al-testing-debugging' },
                { label: 'AL Upgrade & Release', slug: 'cheatsheets/22-al-upgrade-release' },
              ],
            },
          ],
        },
        {
          label: 'Latihan',
          items: [
            { label: 'Latihan', slug: 'latihan' },
            { label: 'Basic', items: [{ autogenerate: { directory: 'latihan/basic' } }] },
            { label: 'Intermediate', items: [{ autogenerate: { directory: 'latihan/intermediate' } }] },
            { label: 'Expert', items: [{ autogenerate: { directory: 'latihan/expert' } }] },
            { label: 'AL', items: [{ autogenerate: { directory: 'latihan/al' } }] },
          ],
        },
        {
          label: 'Referensi',
          items: [
            { label: 'Glosarium', slug: 'glosarium' },
            { label: 'Referensi resmi', slug: 'referensi' },
          ],
        },
      ],
      defaultLocale: 'root',
      locales: {
        root: { label: 'Bahasa Indonesia', lang: 'id' },
      },
    }),
  ],
});
