// Status: Belum dikompilasi — sesuaikan signature event dengan symbols BC 29.x
codeunit 50104 "MYP Customer Test"
{
    Subtype = Test;
    TestPermissions = Disabled;

    [Test]
    procedure TestSetCustomerInternalNote()
    var
        Customer: Record Customer;
        ExpectedNote: Text[100];
    begin
        // [GIVEN] Customer demo baru di sandbox terisolasi
        ExpectedNote := 'Catatan uji MYP sandbox';
        Customer.Init();
        Customer."No." := 'MYP-TEST-01';
        Customer.Name := 'Pelanggan Uji MYP';
        Customer."MYP Internal Note" := ExpectedNote;
        Customer.Insert();

        // [WHEN] Record dibaca ulang dari database uji
        Customer.Get('MYP-TEST-01');

        // [THEN] Nilai field kustom tersimpan sesuai input
        if Customer."MYP Internal Note" <> ExpectedNote then
            Error('Ekspektasi MYP Internal Note "%1", aktual "%2".', ExpectedNote, Customer."MYP Internal Note");
    end;

    [Test]
    procedure TestEmptyInternalNoteDetected()
    var
        Customer: Record Customer;
    begin
        // [GIVEN] Customer demo dengan MYP Internal Note kosong
        Customer.Init();
        Customer."No." := 'MYP-TEST-02';
        Customer.Name := 'Pelanggan Tanpa Catatan';
        Customer.Insert();

        // [WHEN] Memeriksa kelengkapan catatan demo sebelum transaksi
        Customer.Get('MYP-TEST-02');

        // [THEN] Field terbaca kosong untuk skenario validasi negatif
        if Customer."MYP Internal Note" <> '' then
            Error('Ekspektasi MYP Internal Note kosong, aktual "%1".', Customer."MYP Internal Note");
    end;
}
