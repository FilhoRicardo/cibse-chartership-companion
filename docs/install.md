# Install the companion

Choose **one** assistant below. You can install directly from the downloads on this page without cloning the repository. The diagrams show the steps. Menu names vary by account.

## ChatGPT

[![Download ChatGPT ZIP](download-chatgpt.svg)](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/download/v0.3.1/cibse-chatgpt.zip)

```mermaid
flowchart LR
    A["Keep the ZIP closed"] --> B["Plugins → Add"]
    B --> C["Upload plugin<br/>or Add ZIP file"]
    C --> D["Choose cibse-chatgpt.zip"]
```

1. On a computer, open [ChatGPT Plugins](https://chatgpt.com/plugins) in a browser. Use the account where you want your companion.
2. Select **Add** at the top right. Choose **Add ZIP file** or **Upload plugin** and select `cibse-chatgpt.zip`. If your browser extracted it, download again with automatic extraction disabled.
3. Review the plugin details, finish the import and choose **Install** if prompted. Look for **CIBSE Chartership Companion** or **cibse** in your plugins. Select the companion in a new conversation.

**No upload option?** Check that you're using ChatGPT on the web. A managed workspace may require an administrator to enable uploads. [OpenAI's plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) explains availability. Uploading your own copy does not list it in the public directory.

## Claude

[![Download Claude ZIP](download-claude.svg)](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/download/v0.3.1/cibse-claude.zip)

```mermaid
flowchart TD
    A["cibse-claude.zip"] --> B["Claude web or desktop"]
    A --> C["Claude Code"]
    B --> D["Customize → Plugins<br/>Upload custom plugin"]
    C --> E["Extract ZIP<br/>Open terminal in that folder"]
    E --> F["claude --plugin-dir ."]
```

**Web or desktop** — open [Customize](https://claude.ai/customize), select **Plugins** and use the custom plugin upload option if your account offers it. Choose the zipped file, then open a new chat. See [Anthropic's plugin guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) if the option is missing.

**Claude Code** — extract the ZIP first. Open a terminal in the folder containing `README.md` and `skills`. Run the following command and enter `/cibse:start` in the session. This loads the plugin for that session.

```sh
claude --plugin-dir .
```

## Codex CLI

[![Download Codex ZIP](download-codex.svg)](https://github.com/FilhoRicardo/cibse-chartership-companion/releases/download/v0.3.1/cibse-codex.zip)

```mermaid
flowchart LR
    A["Extract ZIP"] --> B["Open terminal<br/>beside README.md"]
    B --> C["Add local<br/>marketplace"]
    C --> D["Install cibse"]
    D --> E["New session"]
```

1. Extract `cibse-codex.zip` somewhere you can keep. Open the folder containing `README.md` and `plugins`. On Windows, right-click the folder background and choose **Open in Terminal**.
2. With the Codex CLI installed, run each command in order. The dot means the current folder.

```sh
codex plugin marketplace add .
codex plugin add cibse@chartership-tools
```

3. Start a fresh Codex session. If the marketplace can't be found, check that the extracted folder includes the hidden `.agents` directory and run the first command from its parent.

## Your first conversation

> Let's start my chartership journey.

Try a **fictional demo** without connecting anything. For your own journey, [connect Notion](connect.md), supply a private home page and review the proposed setup. You can say “I'm unsure” when asked about your CIBSE route. Keep the private home link for your next conversation.

[See all eight skills](plugin.md) · [Return to downloads](../README.md) · [Report a problem with fictional data](https://github.com/FilhoRicardo/cibse-chartership-companion/issues)
