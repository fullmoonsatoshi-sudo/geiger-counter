# 位置連動ガイガーカウンター

スマホのGPSで今いる場所を取り、近くのモニタリングポストの空間線量率を距離で補間して、ガイガーカウンター風に表示します。

- データ:原子力規制委員会「放射線モニタリング情報共有・公表システム(RAMIS)」https://www.ramis.nra.go.jp/
  - 利用条件:原子力規制委員会ウェブサイト利用規約(商用利用可、出典表示が必要、CC BY 4.0互換)https://www.nra.go.jp/nra/site/copyright.html
  - 出典表示:「出典:原子力規制委員会 放射線モニタリング情報共有・公表システムの測定値をもとに加工して作成」
- 更新:GitHub Actions が15分ごとに最新値を取り込み、GitHub Pages に公開します(データはコミットせず、公開物だけを差し替えます)。
- 取り込めなかったときは `site/data.json` の保存データ(約10km四方ごとの代表値)を使います。

## Androidアプリ
- `site/index.html` の画面を Capacitor でAndroidアプリにしています。GPSは端末の位置情報、広告は Google AdMob(バナー+リワード広告。リワードを1本見ると24時間広告なし)。
- `.github/workflows/android.yml` が、テスト用APKとPlayストア用AABを作ります(Actions の実行結果の Artifacts からダウンロード)。
- AdMob:アプリID `ca-app-pub-3267026111299066~1555109762`、バナー `.../6729038681`、リワード `.../9242028099`。テスト用APKはテスト広告、AAB は本番広告で作られます。
- プライバシーポリシー:https://sites.google.com/view/geiger-counter-privacy (Googleサイト)
- 公開前にやること:署名鍵を Secrets(`ANDROID_KEYSTORE_BASE64` `ANDROID_KEYSTORE_PASSWORD` `ANDROID_KEY_ALIAS` `ANDROID_KEY_PASSWORD`)に登録する
