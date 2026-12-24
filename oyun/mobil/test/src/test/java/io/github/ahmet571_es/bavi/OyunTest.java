package io.github.ahmet571_es.bavi;
import static org.junit.Assert.*;
import android.graphics.*; import android.net.Uri; import android.os.*; import android.view.*; import android.webkit.*; import android.widget.FrameLayout; import android.content.*;
import java.io.*; import java.util.*; import java.util.concurrent.TimeUnit;
import org.junit.*; import org.junit.runner.RunWith; import org.robolectric.*; import org.robolectric.android.controller.ActivityController; import org.robolectric.annotation.*; import org.robolectric.shadows.*;
@RunWith(RobolectricTestRunner.class) @Config(sdk = {26, 33, 36}, application = android.app.Application.class) @LooperMode(LooperMode.Mode.PAUSED)
public class OyunTest {
  ActivityController<Oyun> c; Oyun o; WebView w;
  static Object al(Object n, String a) throws Exception { java.lang.reflect.Field f = Oyun.class.getDeclaredField(a); f.setAccessible(true); return f.get(n); }
  @Before public void ac() throws Exception { c = Robolectric.buildActivity(Oyun.class).setup(); o = c.get(); ShadowLooper.idleMainLooper(600, TimeUnit.MILLISECONDS); w = (WebView) al(o, "web"); }
  @Test public void acilir() throws Exception {
    assertEquals(Oyun.BASLA, Shadows.shadowOf(w).getLastLoadedUrl()); assertTrue(w.getSettings().getJavaScriptEnabled()); assertTrue(w.getSettings().getDomStorageEnabled()); assertFalse(w.getSettings().getMediaPlaybackRequiresUserGesture()); assertTrue(w.isAttachedToWindow());
    assertEquals("Bavi ve Unutkan", o.getString(R.string.ad)); assertTrue(o.getDrawable(R.mipmap.simge) instanceof android.graphics.drawable.AdaptiveIconDrawable);
    c.pause().stop(); c.start().resume(); c.windowFocusChanged(true); Object k = Shadows.shadowOf(w).getJavascriptInterface("Telefon"); assertNotNull(k);
    java.lang.reflect.Method y = k.getClass().getMethod("kaydet", String.class), r = k.getClass().getMethod("oku"), p = k.getClass().getMethod("kopyala", String.class); y.setAccessible(true); r.setAccessible(true); p.setAccessible(true);
    y.invoke(k, "{\"v\":2}"); assertEquals("{\"v\":2}", r.invoke(k)); assertEquals("{\"v\":2}", o.getSharedPreferences("kayit", 0).getString("oyun", "")); p.invoke(k, "KOD"); ShadowLooper.idleMainLooper();
    assertEquals("KOD", ((ClipboardManager) o.getSystemService(Context.CLIPBOARD_SERVICE)).getPrimaryClip().getItemAt(0).getText().toString()); c.pause().stop().destroy();
  }
  @Test public void dosyalar() throws Exception {
    File kok = new File("/tmp/apk/assets/www"); int n = 0; Deque<File> q = new ArrayDeque<>(List.of(kok));
    while (!q.isEmpty()) for (File f : q.pop().listFiles()) { if (f.isDirectory()) { q.push(f); continue; }
      WebResourceResponse r = Oyun.dosya(o.getAssets(), Uri.parse("https://" + Oyun.EV + f.getPath().substring(kok.getPath().length()))); assertEquals(f.getPath(), 200, r.getStatusCode()); assertEquals(f.getPath(), f.getName().endsWith(".bin"), "application/octet-stream".equals(r.getMimeType())); if (n % 25 == 0) assertArrayEquals(java.nio.file.Files.readAllBytes(f.toPath()), r.getData().readAllBytes()); r.getData().close(); n++; }
    System.out.println("SDK " + Build.VERSION.SDK_INT + " dosya " + n); assertTrue(n > 200); assertEquals("text/css", Oyun.dosya(o.getAssets(), Uri.parse(Oyun.BASLA.replace("index.html", "uyg.css"))).getMimeType());
    for (String u : new String[]{"https://" + Oyun.EV + "/yok.js", "https://" + Oyun.EV + "/../AndroidManifest.xml", "https://ornek.com/index.html"}) assertEquals(u, 404, Oyun.dosya(o.getAssets(), Uri.parse(u)).getStatusCode());
  }
  static class Istek extends PermissionRequest { final String ev; final String[] k; String s = ""; Istek(String e, String... k) { ev = e; this.k = k; } public Uri getOrigin() { return Uri.parse(ev); } public String[] getResources() { return k; } public void grant(String[] r) { s += "ver " + String.join(",", r); } public void deny() { s += "ret"; } }
  @Test public void mikrofonIzni() throws Exception {
    String M = PermissionRequest.RESOURCE_AUDIO_CAPTURE, E = "https://" + Oyun.EV; Istek a = new Istek("https://ornek.com", M), b = new Istek(E, PermissionRequest.RESOURCE_VIDEO_CAPTURE), d = new Istek(E, M), e = new Istek(E, M), f = new Istek(E, M);
    o.mikrofon(a); o.mikrofon(b); assertEquals("ret", a.s); assertEquals("ret", b.s); o.mikrofon(d); assertEquals("", d.s); o.onRequestPermissionsResult(1, new String[]{android.Manifest.permission.RECORD_AUDIO}, new int[]{-1}); assertEquals("ret", d.s);
    ac(); o.mikrofon(e); assertEquals("", e.s); o.onRequestPermissionsResult(1, new String[]{android.Manifest.permission.RECORD_AUDIO}, new int[]{0}); assertEquals("ver " + M, e.s); Shadows.shadowOf(o).grantPermissions(android.Manifest.permission.RECORD_AUDIO); o.mikrofon(f); assertEquals("ver " + M, f.s);
  }
  @Test public void geriTusu() throws Exception {
    o.onBackPressed(); ShadowLooper.idleMainLooper(); assertTrue(String.valueOf(Shadows.shadowOf(w).getLastEvaluatedJavascript()).contains("geri()"));
    ValueCallback<String> v = Shadows.shadowOf(w).getLastEvaluatedJavascriptCallback(); v.onReceiveValue("true"); assertFalse(o.isFinishing());
  }
  @Test @Config(sdk = {33, 36}) public void centik() throws Exception {
    FrameLayout k = (FrameLayout) al(o, "kok"); float d = o.getResources().getDisplayMetrics().density;
    k.dispatchApplyWindowInsets(new WindowInsets.Builder().setInsets(WindowInsets.Type.displayCutout(), Insets.of(0, (int) (44 * d), 0, 0)).setInsets(WindowInsets.Type.ime(), Insets.of(0, 0, 0, 300)).build());
    assertEquals(44, al(o, "ust")); assertEquals(300, k.getPaddingBottom()); assertTrue(Shadows.shadowOf(w).getLastEvaluatedJavascript().contains("kenar(44,0)"));
  }
}
