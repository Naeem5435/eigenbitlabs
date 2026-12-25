# Eigenbit Labs

Naeem Ullah’s portfolio of independent machine learning, wireless and embedded engineering projects.

[Portfolio](https://naeem5435.github.io/eigenbitlabs/) · [Projects](https://naeem5435.github.io/eigenbitlabs/projects.html)

## View the site

Open `index.html` in a browser, or run `python3 -m http.server 3000` from the repository root and visit http://localhost:3000/. The clipboard button needs HTTPS or localhost. The email link also works without JavaScript.

The theme follows the device setting until a visitor chooses light or dark mode from the header. The browser saves that choice locally. Select a project diagram to inspect it in a zoomable viewer. Escape closes the viewer.

The HTML files are ready to publish on GitHub Pages from the repository root. All internal navigation and assets use relative paths. No server, API key, external font provider or build service is needed for hosting.

## Update the portfolio

1. Edit project descriptions, results and services in `tools/work.py`. The first three entries appear on the home page. To add a project, choose a unique URL slug and one of the existing filter groups, then add a WebP cover in `assets/covers/` and a project figure in `assets/projects/`.
2. Edit the shared page templates, contact links and navigation in `tools/build.py`. Edit the layout in `css/site.css` and interactions in `js/site.js`. The eigenvector example on the About page uses `tools/pca.svg` and `js/pca.js`.
3. Run `python3 -B tools/build.py` with Python 3.9 or later. This refreshes the generated HTML. Delete obsolete project HTML files if you remove or rename projects. Commit the generated pages along with the source files.

Check the project filters, mobile menu, email link, project diagrams and the About page’s sample button before publishing. The project details include test conditions and distinguish simulations from hardware results.

## Images and fonts

The chip and project covers are illustrative artwork. The project pages use technical figures and screenshots from the actual projects, including [DocChat](https://github.com/Naeem5435/doc-chat). The radio cover is a procedural waveform. The two chip illustrations, document, CPU, plant and circuit board covers are AI-generated illustrations. The portrait comes from the original portfolio. Geist and Geist Mono are bundled under the SIL Open Font License in `assets/fonts/`. The GitHub icon comes from Simple Icons.

## Use a standalone domain

The default search and sharing address is https://eigenbitlabs.nu817633.workers.dev/. To use your own address, keep the same files and choose one hosting option.

- **GitHub Pages** — Verify the domain with GitHub first. In the repository’s Settings → Pages, save your custom domain. Configure the DNS records at your domain provider following [GitHub’s instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). For a www subdomain, the CNAME target is `naeem5435.github.io` with no path. Enable HTTPS once the certificate is ready. Preserve the CNAME file GitHub creates when using branch publishing.
- **Another static host** — Upload the contents of the website ZIP to the public directory with index.html at its root. Connect your domain and enable HTTPS using that host’s instructions.

For either option, replace the example address below with your actual site address and run the command in the source folder. Publish the regenerated HTML and sitemap together. Repeat the command with the same address for future builds. Omitting the flag restores the default address. Include robots.txt in each deployment.

```sh
python3 -B tools/build.py --base-url https://www.example.com/
```

Open the homepage, a nested project, the email link and /sitemap.xml at the new address. The email button opens the visitor’s email app. Setting up a custom email mailbox is separate from connecting the domain.

## Local viewing

Extract the entire website ZIP before opening index.html. If the browser restricts local files, run the local server command above. All portfolio content, fonts and illustrations are included. External project repositories and freelance profiles need internet access.
