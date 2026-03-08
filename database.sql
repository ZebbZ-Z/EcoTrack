-- Tables
create table if not exists Stores (
    StoreID integer primary key autoincrement,
    Name text not null,
    city text not null
);

create table if not exists Products (
    ProductID integer primary key autoincrement,
    Name text not null,
    Category text not null
);

create table if not exists Offers (
    OfferID integer primary key autoincrement,
    StoreID integer not null,
    ProductID integer not null,
    DiscountPrice real not null,
    Status text default 'Available',
    foreign key (StoreID) references Stores(StoreID),
    foreign key (ProductID) references Products(ProductID)
);

create table if not exists Users (
    UserID integer primary key autoincrement,
    Name text not null,
    TotalEcoPoints int default 0
);

create table if not exists Transactions (
    TransactionID integer primary key autoincrement,
    UserID integer not null,
    OfferID integer not null,
    PurchaseDate datetime default current_timestamp,
    foreign key (UserID) references Users(UserID),
    foreign key (OfferID) references Offers(OfferID)
);

-- Trigger
create trigger if not exists update_eco_points
after insert on Transactions
begin
    update Users
    set TotalEcoPoints = TotalEcoPoints + 10
    where UserID = new.UserID;
end;

-- View
create view if not exists CategoryStats as
select p.Category, count(o.OfferID) as TotalOffers
from Products p
join Offers o on p.ProductID = o.ProductID
group by p.Category;
