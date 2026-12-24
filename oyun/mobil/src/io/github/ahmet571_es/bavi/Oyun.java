package io.github.ahmet571_es.bavi;

import android.Manifest;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.SharedPreferences;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageManager;
import android.content.res.AssetManager;
import android.graphics.Insets;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.window.OnBackInvokedDispatcher;
import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.Arrays;
import java.util.Collections;
import java.util.Locale;
import java.util.Map;

/** Oyunun tek ekranı: paketteki dosyaları (assets/www) internetsiz gösterir. */
public final class Oyun extends Activity {
    // Kayıt bu adrese bağlıdır, sonraki sürümlerde DEĞİŞTİRİLMEMELİ. Adres Google'ın bu iş için ayırdığı, gerçekte var olmayan bir adrestir.
    static final String EV = "appassets.androidplatform.net";
    static final String BASLA = "https://" + EV + "/index.html";
    private static final Map<String, String> BASLIK = Collections.singletonMap("Cache-Control", "no-store");

    private FrameLayout kok;
    private WebView web;
    private boolean yuklendi;
    private int ust, alt;
    private PermissionRequest bekleyen;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        kok = new FrameLayout(this);
        kok.setBackgroundColor(getColor(R.color.gunes));
        setContentView(kok);
        if (Build.VERSION.SDK_INT >= 30) getWindow().setDecorFitsSystemWindows(false);
        else getWindow().setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_ADJUST_PAN);
        if (Build.VERSION.SDK_INT >= 33)
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(OnBackInvokedDispatcher.PRIORITY_DEFAULT, this::geri);
        webKur();
        kok.setOnApplyWindowInsetsListener((v, i) -> { kenar(i); return i; });
        kok.postDelayed(this::yukle, 400);      // kenar bilgisi hiç gelmezse de açılsın
        tamEkran();
    }

    private void webKur() {
        web = new WebView(this);
        web.setBackgroundColor(getColor(R.color.gunes));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setLongClickable(true);
        if ((getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE) != 0) WebView.setWebContentsDebuggingEnabled(true);
        WebSettings a = web.getSettings();
        a.setJavaScriptEnabled(true);
        a.setDomStorageEnabled(true);
        a.setMediaPlaybackRequiresUserGesture(false);
        a.setAllowFileAccess(false);
        a.setAllowContentAccess(false);
        a.setTextZoom(100);                     // oyun düzeni sabit; telefonun yazı büyütmesi kutuları taşırmasın
        a.setSupportZoom(false);
        web.addJavascriptInterface(new Kopru(), "Telefon");
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(PermissionRequest r) { runOnUiThread(() -> mikrofon(r)); }

            @Override
            public void onPermissionRequestCanceled(PermissionRequest r) { if (r == bekleyen) bekleyen = null; }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return dosya(getAssets(), r.getUrl()); }

            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !EV.equals(r.getUrl().getHost()); }

            @Override
            public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {      // bellek azalınca WebView kapanırsa oyunu yeniden aç
                if (v == web) { kok.removeAllViews(); v.destroy(); yuklendi = false; webKur(); yukle(); }
                return true;
            }
        });
        kok.addView(web, new FrameLayout.LayoutParams(-1, -1));
    }

    /** Yalnız oyunun kendi sayfasına ve yalnız mikrofon verilir; telefonun izni yoksa önce o sorulur. */
    void mikrofon(PermissionRequest r) {
        if (!EV.equals(r.getOrigin().getHost()) || !Arrays.asList(r.getResources()).contains(PermissionRequest.RESOURCE_AUDIO_CAPTURE)) { r.deny(); return; }
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) { r.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE}); return; }
        if (bekleyen != null) bekleyen.deny();
        bekleyen = r;
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 1);
    }

    @Override
    public void onRequestPermissionsResult(int kod, String[] izinler, int[] sonuc) {
        super.onRequestPermissionsResult(kod, izinler, sonuc);
        PermissionRequest r = bekleyen;
        bekleyen = null;
        if (kod != 1 || r == null) return;
        if (sonuc.length > 0 && sonuc[0] == PackageManager.PERMISSION_GRANTED) r.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
        else r.deny();
    }

    /** Paketteki dosyayı döndürür; paket dışındaki her istek 404 olur. */
    static WebResourceResponse dosya(AssetManager paket, Uri u) {
        String yol = u.getPath();
        if (EV.equals(u.getHost()) && yol != null && !yol.contains("..")) {
            if (yol.equals("/")) yol = "/index.html";
            try {
                InputStream g = paket.open("www" + yol);
                return new WebResourceResponse(tur(yol), metin(yol) ? "utf-8" : null, 200, "OK", BASLIK, g);
            } catch (IOException e) { /* yok */ }
        }
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", BASLIK, new ByteArrayInputStream(new byte[0]));
    }

    private static boolean metin(String y) { return !y.endsWith(".webp") && !y.endsWith(".woff2") && !y.endsWith(".bin"); }

    private static String tur(String y) {
        switch (y.substring(y.lastIndexOf('.') + 1)) {
            case "html": return "text/html";
            case "js": return "text/javascript";
            case "css": return "text/css";
            case "json": return "application/json";
            case "webp": return "image/webp";
            case "woff2": return "font/woff2";
            default: return "application/octet-stream";      // .bin: dinleme motoru
        }
    }

    private void yukle() {
        if (yuklendi || web == null) return;
        yuklendi = true;
        web.loadUrl(BASLA);
    }

    /** Çentik payını sayfaya bildirir, klavye açılınca oyunu yukarı alır. */
    private void kenar(WindowInsets i) {
        int u = 0, a = 0;
        if (Build.VERSION.SDK_INT >= 30) {
            Insets c = i.getInsets(WindowInsets.Type.displayCutout());
            u = c.top; a = c.bottom;
            kok.setPadding(c.left, 0, c.right, i.getInsets(WindowInsets.Type.ime()).bottom);
        } else if (Build.VERSION.SDK_INT >= 28 && i.getDisplayCutout() != null) {
            u = i.getDisplayCutout().getSafeInsetTop(); a = i.getDisplayCutout().getSafeInsetBottom();
        }
        float d = getResources().getDisplayMetrics().density;
        u = (int) Math.ceil(u / d); a = (int) Math.ceil(a / d);
        boolean yeni = u != ust || a != alt;
        ust = u; alt = a;
        if (!yuklendi) yukle();
        else if (yeni) web.evaluateJavascript(String.format(Locale.ROOT, "window.kenar&&kenar(%d,%d)", ust, alt), null);
    }

    @SuppressWarnings("deprecation")
    private void tamEkran() {
        Window w = getWindow();
        if (Build.VERSION.SDK_INT >= 30) {
            WindowInsetsController k = w.getInsetsController();
            if (k == null) return;
            k.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            k.hide(WindowInsets.Type.systemBars());
        } else {
            w.getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    /** Geri: açık pencereyi kapatır, oyundaysa haritaya döner, haritadaysa uygulamadan çıkar. */
    private void geri() {
        web.evaluateJavascript("!!(window.geri&&geri())", s -> { if (!"true".equals(s)) moveTaskToBack(true); });
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() { geri(); }

    @Override
    public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) tamEkran(); }

    @Override
    protected void onPause() { web.onPause(); super.onPause(); }

    @Override
    protected void onResume() { super.onResume(); web.onResume(); }

    @Override
    protected void onDestroy() { kok.removeAllViews(); web.destroy(); super.onDestroy(); }

    /** Sayfanın telefondan istediği işler (uyg.js kullanır). */
    private final class Kopru {
        private final SharedPreferences p = getSharedPreferences("kayit", MODE_PRIVATE);

        @JavascriptInterface public void kaydet(String s) { p.edit().putString("oyun", s).apply(); }
        @JavascriptInterface public String oku() { return p.getString("oyun", ""); }
        @JavascriptInterface public String kenar() { return ust + "," + alt; }
        @JavascriptInterface public void kopyala(String s) {
            runOnUiThread(() -> ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("Bavi yedek", s)));
        }
    }
}
