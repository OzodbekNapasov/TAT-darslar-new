// AE skript sinovi: kompozitsiya + matn qatlami yaratadi, .aep va .aepx saqlaydi, chiqadi.
(function () {
  var dir = "C:/Users/SAVITAR/Desktop/Ish va o'qish/TAT darslari/_video/ae-test/";
  app.beginSuppressDialogs();
  try {
    app.newProject();
    var comp = app.project.items.addComp("TEST_COMP", 1920, 1080, 1, 4, 30);
    comp.layers.addSolid([0.06, 0.12, 0.25], "BG", 1920, 1080, 1);
    var t = comp.layers.addText("Placeholder");
    t.name = "TITLE";
    var sp = t.property("Source Text");
    var td = sp.value;
    td.fontSize = 120;
    td.fillColor = [1, 1, 1];
    td.justification = ParagraphJustification.CENTER_JUSTIFY;
    sp.setValue(td);
    t.property("Position").setValue([960, 560]);
    var op = t.property("Opacity");
    op.setValueAtTime(0, 0);
    op.setValueAtTime(1, 100);
    comp.comment = "OK " + app.version;
    app.project.save(new File(dir + "smoke.aep"));
    app.project.save(new File(dir + "smoke.aepx"));
  } catch (e) {
    try {
      app.project.items.addComp("ERROR: " + e.toString().substr(0, 200), 100, 100, 1, 1, 1);
      app.project.save(new File(dir + "smoke_error.aepx"));
    } catch (e2) {}
  }
  app.endSuppressDialogs(false);
  app.quit();
})();
