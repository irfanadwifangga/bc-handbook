// Status: Belum dikompilasi — sesuaikan signature event dengan symbols BC 29.x
permissionset 50103 "MYP Demo Permissions"
{
    Assignable = true;
    Caption = 'MYP Demo Permissions';

    Permissions =
        tabledata Customer = RM,
        page "Customer Card" = X,
        codeunit "MYP Sales Post Events" = X;
}
