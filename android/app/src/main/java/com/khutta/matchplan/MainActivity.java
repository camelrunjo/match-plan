package com.khutta.matchplan;

import android.annotation.SuppressLint;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.Toast;
import androidx.activity.ComponentActivity;
import androidx.activity.OnBackPressedCallback;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.webkit.WebViewAssetLoader;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/** Shows the app's own page, which is inside the package. Nothing is loaded from a website. */
public class MainActivity extends ComponentActivity {
    private static final String HOME = "https://appassets.androidplatform.net/assets/www/index.html";
    private WebView web;
    private String pending = "";
    private ValueCallback<Uri[]> picking;
    private ActivityResultLauncher<String> saver;
    private ActivityResultLauncher<String[]> opener;

    // Back: close an open sheet, then one step back in the app; on the first screen it leaves the app
    private static final String BACK = "(function(){if(!document.getElementById('dlg'))return 'page';var d=document.querySelector('dialog[open]');if(d){var x=d.querySelector('[data-act=x]');x?x.click():d.close();return 'done'}"
        + "var b=document.querySelector('[data-act=hback]')||document.querySelector('[data-act=hhome]');if(b){b.click();return 'done'}return 'leave'})()";

    @SuppressLint("SetJavaScriptEnabled")
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        saver = registerForActivityResult(new ActivityResultContracts.CreateDocument("application/json"), this::write);
        opener = registerForActivityResult(new ActivityResultContracts.OpenDocument(), uri -> { if (picking != null) picking.onReceiveValue(uri == null ? null : new Uri[]{uri}); picking = null; });

        FrameLayout root = new FrameLayout(this);
        View bar = new View(this); bar.setBackgroundColor(getColor(R.color.blue));
        web = new WebView(this); web.setBackgroundColor(getColor(R.color.page));
        root.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        root.addView(bar, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0));
        setContentView(root);
        WindowCompat.getInsetsController(getWindow(), root).setAppearanceLightStatusBars(false);
        ViewCompat.setOnApplyWindowInsetsListener(root, (v, all) -> {
            Insets i = all.getInsets(WindowInsetsCompat.Type.systemBars() | WindowInsetsCompat.Type.displayCutout() | WindowInsetsCompat.Type.ime());
            FrameLayout.LayoutParams w = (FrameLayout.LayoutParams) web.getLayoutParams(); w.setMargins(i.left, i.top, i.right, i.bottom); web.setLayoutParams(w);
            FrameLayout.LayoutParams b = (FrameLayout.LayoutParams) bar.getLayoutParams(); b.height = i.top; bar.setLayoutParams(b);
            return WindowInsetsCompat.CONSUMED;
        });

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setAllowFileAccess(false); s.setAllowContentAccess(false); s.setTextZoom(100);
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("Chrome/(\\d+)").matcher(s.getUserAgentString());
        if (m.find() && Integer.parseInt(m.group(1)) < 123) Toast.makeText(this, R.string.old, Toast.LENGTH_LONG).show();
        WebViewAssetLoader files = new WebViewAssetLoader.Builder().addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this)).build();
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return files.shouldInterceptRequest(r.getUrl()); }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                if (WebViewAssetLoader.DEFAULT_DOMAIN.equals(r.getUrl().getHost())) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, r.getUrl())); } catch (Exception ignored) { }
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> done, FileChooserParams p) {
                if (picking != null) picking.onReceiveValue(null);
                picking = done; opener.launch(new String[]{"application/json", "text/plain", "application/octet-stream"}); return true;
            }
        });
        web.addJavascriptInterface(new Phone(), "Phone");
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override public void handleOnBackPressed() {
                web.evaluateJavascript(BACK, r -> { if ("\"page\"".equals(r) && web.canGoBack()) web.goBack(); else if (!"\"done\"".equals(r)) moveTaskToBack(true); });
            }
        });
        if (state == null || web.restoreState(state) == null) web.loadUrl(HOME);
    }

    @Override protected void onSaveInstanceState(Bundle out) { super.onSaveInstanceState(out); web.saveState(out); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }

    private void write(Uri uri) {
        if (uri == null) return;
        try (OutputStream o = getContentResolver().openOutputStream(uri)) { o.write(pending.getBytes(StandardCharsets.UTF_8)); Toast.makeText(this, R.string.saved, Toast.LENGTH_SHORT).show(); }
        catch (Exception e) { Toast.makeText(this, R.string.notsaved, Toast.LENGTH_LONG).show(); }
        pending = "";
    }

    /** What the page may ask the phone to do. Only the app's own page is ever loaded in this view. */
    private class Phone {
        @JavascriptInterface public void save(String name, String text) { runOnUiThread(() -> { pending = text; saver.launch(name); }); }
        @JavascriptInterface public void share(String text) {
            runOnUiThread(() -> startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, text), null)));
        }
    }
}
